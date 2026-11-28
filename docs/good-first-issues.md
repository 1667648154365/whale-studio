# Good first issues

These are ready to be opened as GitHub issues and labelled `good first issue`.
Each one is small, verifiable on a single machine, and does not require
understanding the whole design.

---

## 1. Windows one-click wrapper for `scripts/verify_bridge.py`

**Why:** the fastest way for a newcomer to confirm the DSH ↔ Bridge link works
is to double-click something and read a green result.

**Scope**
- Add `scripts/verify-bridge.bat` that finds a Python 3.10+ interpreter
  (`py -3`, then `python`, then `python3`) and runs `scripts/verify_bridge.py`.
- Print the report in a window that stays open on failure (`pause`).
- Update `README.md` with one line: `scripts/verify-bridge.bat` for Windows,
  `python scripts/verify_bridge.py` elsewhere.

**Acceptance**
- On a machine with the bridge running, the wrapper prints `RESULT: OK`.
- On a machine without `~/.dsh/mcp-bridge.json`, it prints the same
  human-readable "discovery file not found" hint and exits non-zero.

---

## 2. Step-by-step guide: connect Codex CLI to DSH

**Why:** the README states the round trip works, but a reader has no
instructions to reproduce it from scratch.

**Scope**
- `docs/connect-codex.md`: prerequisites, the `config.toml` block, how to find
  the bridge discovery file, how to run a first `dsh_list_sessions` call.
- Include what a successful handshake looks like (server name + protocol
  version) and the two most common failures (plugin not enabled, DSH not
  running).
- Link it from `README.md` next to the verify command.

**Acceptance**
- Someone following only this document can reach a live `dsh_list_sessions`
  result without asking questions.
- Every command is copy-pasteable on Windows and macOS/Linux.

---

## 3. Clickable static prototype of the UI concept

**Why:** the concept image is the most persuasive artefact in the repo, but it
cannot be explored. A single HTML page makes the idea tangible.

**Scope**
- `prototype/index.html` — self-contained, no build step, no external assets.
- Left rail (individual chats, group conversation, projects) and a central
  conversation pane with one mock exchange between three agents.
- Clicking a rail item swaps the pane content (plain JS, data attributes).
- Add a "This is a mock — no backend" banner.

**Acceptance**
- Opens by double-clicking the file (`file://`), works offline.
- No console errors; keyboard focus reaches every clickable item.

---

## How to use these

1. Open each as a separate issue, title = the heading.
2. Add labels: `good first issue`, `documentation` or `enhancement`.
3. Link issue 1 from the README so the first thing a visitor sees is
   "run this, you should see OK".
