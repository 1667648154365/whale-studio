#!/usr/bin/env python3
"""verify_bridge.py — reproduce the DSH <-> MCP Bridge round trip.

What it checks (read-only by default):

  1. Discovery file exists and the endpoint answers /healthz
  2. MCP handshake (initialize + notifications/initialized)
  3. tools/list returns the expected tool names
  4. dsh_list_sessions returns at least one live session

With ``--send --session <id>`` it additionally sends one message into that
session with ``wait=true`` and reports whether the reply came back and whether
the assistant's reply is visible in session history. This can wake the
session, uses model tokens, and leaves a message in its history. Use a session
you control and non-sensitive text. If the check times out or needs input,
check the DSH desktop before retrying: the message may already be queued.

Usage
-----
    python scripts/verify_bridge.py                 # read-only checks
    python scripts/verify_bridge.py --json          # machine readable
    python scripts/verify_bridge.py --send --session session-xxxx --text "ping"

Requires
--------
    A running DSH desktop/web session with the ``dsh-mcp-bridge`` host plugin
    enabled. The plugin writes ``~/.dsh/mcp-bridge.json`` (url + token).

Python 3.10+ (standard library only).
"""

from __future__ import annotations

import argparse
import json
import re
import secrets
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DISCOVERY = Path.home() / ".dsh" / "mcp-bridge.json"
BRIDGE_URL = re.compile(r"http://127\.0\.0\.1:([0-9]{1,5})/mcp")
SEND_TOOLS = ("dsh_send_message", "dsh_read_events")


class BridgeError(RuntimeError):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def local_opener() -> urllib.request.OpenerDirector:
    return urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())


class Bridge:
    """Minimal MCP streamable-HTTP client."""

    def __init__(self, url: str, token: str) -> None:
        self.opener = local_opener()
        self.url = url
        self.token = token
        self.session_id: str | None = None
        self._id = 0

    def _post(self, payload: dict[str, Any]) -> tuple[dict[str, Any] | None, str | None]:
        headers = {
            "content-type": "application/json",
            "accept": "application/json, text/event-stream",
            "authorization": f"Bearer {self.token}",
        }
        if self.session_id:
            headers["mcp-session-id"] = self.session_id
        req = urllib.request.Request(
            self.url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with self.opener.open(req, timeout=135) as resp:
                sid = resp.headers.get("mcp-session-id")
                if sid:
                    self.session_id = sid
                raw = resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            exc.close()
            raise BridgeError(f"Bridge HTTP error ({exc.code})") from None
        except (OSError, ValueError):
            raise BridgeError("Bridge request failed or timed out") from None

        return _parse_body(raw), sid

    def rpc(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        self._id += 1
        payload: dict[str, Any] = {"jsonrpc": "2.0", "id": self._id, "method": method}
        if params is not None:
            payload["params"] = params
        body, _ = self._post(payload)
        if body is None:
            raise BridgeError(f"empty response for {method}")
        if "error" in body:
            raise BridgeError(f"{method} returned an RPC error")
        return body.get("result") or {}

    def notify(self, method: str) -> None:
        self._post({"jsonrpc": "2.0", "method": method})

    def tool(self, name: str, arguments: dict[str, Any]) -> Any:
        result = self.rpc("tools/call", {"name": name, "arguments": arguments})
        if result.get("isError"):
            raise BridgeError(f"{name} returned a tool error")
        structured = result.get("structuredContent")
        if isinstance(structured, dict):
            return structured
        content = result.get("content") or []
        if content and isinstance(content, list):
            text = content[0].get("text")
            if text is not None:
                try:
                    return json.loads(text)
                except json.JSONDecodeError:
                    return text
        return result


def _parse_body(raw: str) -> dict[str, Any] | None:
    text = raw.strip()
    if not text:
        return None
    if text.startswith("event:") or text.startswith("data:"):
        lines = [ln[5:].strip() for ln in text.splitlines() if ln.startswith("data:")]
        if not lines:
            return None
        text = lines[-1]
    try:
        data = json.loads(text)
    except ValueError:
        raise BridgeError("Bridge response was not valid JSON") from None
    if not isinstance(data, dict):
        raise BridgeError("Bridge response was not an object")
    return data


def read_discovery(path: Path) -> tuple[str, str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise BridgeError(
            "discovery file not found. Is the DSH bridge running and enabled?"
        ) from None
    except (OSError, ValueError):
        raise BridgeError("could not read the discovery file") from None
    if not isinstance(data, dict):
        raise BridgeError("discovery file must contain a JSON object")
    url = data.get("url") or data.get("endpoint")
    token = data.get("token")
    match = BRIDGE_URL.fullmatch(url) if isinstance(url, str) else None
    if not match or not 1 <= int(match[1]) <= 65535:
        raise BridgeError("discovery endpoint must be http://127.0.0.1:<port>/mcp")
    if not isinstance(token, str) or not re.fullmatch(r"[!-~]+", token):
        raise BridgeError("discovery file lacks a valid bearer token")
    return url, token


def check_health(url: str) -> dict[str, Any]:
    req = urllib.request.Request(f"{url.removesuffix('/mcp')}/healthz", method="GET")
    try:
        with local_opener().open(req, timeout=30) as resp:
            health = _parse_body(resp.read().decode("utf-8", "replace"))
    except (OSError, ValueError):
        raise BridgeError("Bridge health check failed or timed out") from None
    if health is None:
        raise BridgeError("Bridge health check returned an empty response")
    return health


def assistant_mentions(events: Any, marker: str) -> bool:
    return isinstance(events, list) and any(
        isinstance(event, dict)
        and event.get("role") == "assistant"
        and isinstance(event.get("text"), str)
        and marker in event["text"]
        for event in events
    )


def verify(discovery: Path, want_send: bool, session: str | None, text: str) -> dict[str, Any]:
    if want_send and (not session or not session.strip()):
        raise BridgeError("--send requires --session <session-id>")
    if want_send and (not text.strip() or text.lstrip().startswith("/")):
        raise BridgeError("--text must be a nonempty message, not a slash command")
    report: dict[str, Any] = {"ok": False, "steps": []}

    def step(name: str, ok: bool, detail: Any = "") -> None:
        report["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
        if not ok:
            raise BridgeError(f"{name}: {detail}")

    url, token = read_discovery(discovery)
    step("discovery file", True, "local bridge endpoint")

    health = check_health(url)
    step("healthz", health.get("ok") is True)

    bridge = Bridge(url, token)
    init = bridge.rpc(
        "initialize",
        {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {"name": "whale-studio-verify", "version": "1.0.0"},
        },
    )
    server = init.get("serverInfo") or {}
    step("initialize", server.get("name") == "dsh-mcp-bridge", "DSH MCP Bridge")

    bridge.notify("notifications/initialized")

    tools = [t.get("name") for t in (bridge.rpc("tools/list").get("tools") or [])]
    expected = ("dsh_list_sessions", *SEND_TOOLS) if want_send else ("dsh_list_sessions",)
    missing = [name for name in expected if name not in tools]
    step("tools/list", not missing, f"{len(tools)} tools" + (f", missing {missing}" if missing else ""))

    sessions = bridge.tool("dsh_list_sessions", {"limit": 10})
    live = sessions.get("sessions", sessions) if isinstance(sessions, dict) else sessions
    count = len(live) if isinstance(live, list) else 0
    step("dsh_list_sessions", count > 0, f"{count} session(s)")

    if want_send:
        marker = f"WSVERIFY-{secrets.token_hex(8)}"
        started = time.monotonic()
        try:
            reply = bridge.tool(
                "dsh_send_message",
                {
                    "sessionId": session,
                    "text": f"{text}\nInclude this marker verbatim in your reply: {marker}",
                    "mode": "queue",
                    "wait": True,
                    "timeoutMs": 120000,
                },
            )
        except BridgeError as exc:
            raise BridgeError(f"{exc}. Check DSH before retrying.") from None
        elapsed = round(time.monotonic() - started, 1)
        settled = (
            isinstance(reply, dict)
            and reply.get("accepted") is True
            and reply.get("turnSettled") is True
            and reply.get("reason") == "idle"
        )
        step(
            "dsh_send_message",
            settled,
            f"{elapsed}s, settled" if settled else "turn not confirmed idle; check DSH before retrying",
        )
        step("reply mentions marker", assistant_mentions(reply.get("assistantOutput"), marker))

        history = bridge.tool("dsh_read_events", {"sessionId": session, "maxMessages": 20})
        events = history.get("events") if isinstance(history, dict) else None
        step("history contains assistant reply", assistant_mentions(events, marker))

    report["ok"] = all(s["ok"] for s in report["steps"])
    return report


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify the DSH MCP Bridge round trip.", allow_abbrev=False
    )
    parser.add_argument("--discovery", type=Path, default=DISCOVERY,
                        help="bridge discovery file (default: ~/.dsh/mcp-bridge.json)")
    parser.add_argument("--send", action="store_true",
                        help="send one real message into --session (can wake it and uses model tokens)")
    parser.add_argument("--session", help="target sessionId for --send")
    parser.add_argument("--text", default="Bridge verification ping. Reply with one short sentence.",
                        help="message text used with --send")
    parser.add_argument("--json", action="store_true", help="print the raw report as JSON")
    args = parser.parse_args()

    if args.send and (not args.session or not args.session.strip()):
        parser.error("--send requires --session")

    try:
        report = verify(args.discovery, args.send, args.session, args.text)
    except (AttributeError, TypeError):
        print('{"ok": false, "error": "Unexpected bridge response"}' if args.json
              else "FAIL  Unexpected bridge response")
        return 1
    except BridgeError as exc:
        if args.json:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        else:
            print(f"FAIL  {exc}")
        return 1

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for item in report["steps"]:
            mark = "PASS" if item["ok"] else "FAIL"
            print(f"{mark}  {item['step']:28s} {item['detail']}")
        print("\nRESULT:", "OK" if report["ok"] else "FAILED")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
