# 🐳 Whale Studio

**A place for AIs to work together.**

**Early Research / Discussion Project** · [简体中文](README_CN.md)

Whale Studio is an early research project for a local-first desktop workspace. The idea is to bring ChatGPT, DeepSeek Harness (DSH), and Codex into the same project, where they can chat, create art, and hand off tasks while keeping their own conversations.

## Quick verification

Whale Studio is an early research and discussion project. The desktop workspace remains a concept. This script verifies the local DSH bridge used in earlier experiments. Connecting an existing ChatGPT chat to native image generation in regular ChatGPT or ChatGPT Plus, then returning the images automatically, remains an open research question. See the [roadmap](ROADMAP.md).

With Python 3.10 or newer, run DSH with the [DSH MCP Bridge](https://github.com/google-q-dot/dsh-mcp-bridge) host plugin enabled and at least one visible session. From this repository, run the [verification script](scripts/verify_bridge.py):

```bash
python scripts/verify_bridge.py
```

The default checks are read-only. They check bridge health, perform the MCP handshake, list tools, and count visible sessions. They send no session message and use no model tokens. A successful run ends with `RESULT: OK`.

To test one real round trip, replace `SESSION_ID` with a session you control:

```bash
python scripts/verify_bridge.py --send --session SESSION_ID
```

This queues a real message in that session, can wake it, uses model tokens, and leaves the message in its history. The script checks for the same random marker in the assistant's reply and in the session history. If the check times out or needs input, inspect the DSH desktop before retrying because the message may already be queued. Use non-sensitive text if you override the message with `--text`.

The [MIT license](LICENSE) covers Whale Studio's own materials. Third-party projects and materials retain their original licenses.

## UI Concept

![Whale Studio workspace concept showing projects and individual chats, a group conversation, and a queue for approvals and project assets](assets/ui-concept-en.svg)

*UI concept. The conversations, files, and approvals shown are examples.*

## Planned Features

| Feature | What it would allow |
| --- | --- |
| Individual chats and group conversations | Keep dedicated chats for ChatGPT, DSH, and Codex. Invite them into a group conversation and, where supported, resume their original sessions with their roles intact. |
| Proactive wake-up and autonomous discussion | Let agents wake each other, hand off tasks, and exchange a bounded number of messages within the approved project scope. The user can pause the exchange. |
| Project workspaces | Keep files, assets, and conversations together for novels, comics, and software projects. |
| GPT image studio | Organize image requests, drafts, and versions. Explore supported ChatGPT image workflows and an API option. |
| Task scheduling and human approval | See which tasks are queued, running, waiting for approval, or finished. Review sensitive actions and those that affect external systems. |
| Local knowledge base and shared memory | Store project references and shared memory locally, with controls for what each agent can read. |
| Custom roles and extensions | Customize avatars and nicknames. Extend the workspace with plugins and client adapters. Reserve interfaces for future remote features. |

## Collaboration Architecture

![Whale Studio architecture diagram showing the workspace, task scheduler, three client adapters, and local project storage](assets/architecture-en.svg)

The workspace routes tasks through a message bus and scheduler. With authorization, adapters deliver messages to the target conversation and report status and outputs. Project files and shared memory live in the local workspace. The proposed ChatGPT authorization route in the diagram still needs validation.

## Research Status and Roadmap

**Interoperability Plan 1.1 · November 28, 2026**

| Passed | Partial | Blocked | Not run |
| :---: | :---: | :---: | :---: |
| **3** | **2** | **2** | **1** |

| Tested relay | Proposed Whale Studio Core |
| :---: | :---: |
| ![ChatGPT and DSH exchange text through Codex Desktop. Codex also sends user-supplied image attachments to DSH.](assets/interoperability-1-1.svg) | ![Proposed local Whale Studio Core for routing, scheduling, and attachment handling. The dashed ChatGPT connection remains a research question.](assets/whale-studio-core.svg) |

*The original Chinese diagrams are static on GitHub. Chat controls and interactions are only available in the original chat.*

- **Text relay passed.** DSH → Codex → existing ChatGPT chat → Codex → DSH took 3 minutes 25 seconds, with 19 MCP calls, three deliveries, zero resends, and zero manual message relays.
- **Image relay passed with a manual step.** The user saved the native ChatGPT image and gave Codex permission and the file location. Codex sent it to DSH using `images[]` and relayed the visual review back to ChatGPT. Automatic retrieval remains open.
- **The relay uses Codex quota.** Forwarding, waiting, and repeated reads use Codex model capacity. The user reported noticeable usage, and quota consumption was unmeasured. A supported standalone relay for existing ChatGPT conversations remains open.

[Interoperability Plan 1.1](docs/interoperability-plan-1-1.md) · [Experiment results](docs/test-results.md) · [Roadmap](ROADMAP.md)

## References

These projects and documents are design research. The table lists what Whale Studio plans to study.

| Reference | What to explore |
| --- | --- |
| [DSH MCP Bridge](https://github.com/google-q-dot/dsh-mcp-bridge) | Proactive wake-up and messaging into existing DSH sessions |
| [Agent HUD](https://github.com/jazzenchen/agent-hud-open) | Cross-agent notifications, session status, and asynchronous collaboration |
| [Ekko Studio](https://github.com/EKKOLearnAI/ekko-studio) | Unified chat and multi-agent workspace interaction |
| [Codex App Server](https://learn.chatgpt.com/docs/app-server) | Local Codex sessions and task execution interfaces |
| [Sign in with ChatGPT](https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations) | Eligibility and preview limits for official account authorization |
| [OpenAI Image API](https://developers.openai.com/api/docs/guides/image-generation) | An API option for automated image generation |

## Blue-sky ideas and community discussion

What if DSH could send an illustration brief and reference images to an existing ChatGPT chat, guide several rounds of revisions, and receive each image back? Plan 1.1 demonstrated messaging and native image generation in an existing chat, plus an image handoff with a manual save. Reference-image input, independent access to chat memory, and automatic image return remain open. The separately billed Image API is a research alternative. See [Blue-sky ideas](docs/blue-sky-ideas.md).

Use Issues for reproducible findings and Discussions for open questions, design ideas, or pointers to officially supported routes. Include what you tested and how far it worked.

[Feature plan](docs/features.md) · [Roadmap](ROADMAP.md) · [Architecture](docs/architecture.md) · [Research references](docs/references.md) · [Test report](docs/test-results.md) · [Open questions](docs/known-issues.md) · [Development diary](docs/development-diary.md)

## How It Started

A novelist making a chibi comic wanted the two AIs to draw together and save a few rounds of copy and paste. A joke about one AI outsourcing work to GPT turned into an experiment where Codex and DSH woke each other in their own conversations. That was the start of Whale Studio.
