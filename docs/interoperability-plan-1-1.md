# 互通方案 1.1 / Interoperability Plan 1.1

[中文首页](../README_CN.md) · [English README](../README.md) · [实测记录 / Reported results](test-results.md)

**2026-11-28 · Early Research / Discussion Project**

本方案记录 Codex Desktop 在普通 ChatGPT 和 DeepSeek Harness（DSH）的既有会话之间中转的实测流程。Whale Studio 桌面工作台仍处于概念阶段。

This plan documents the tested relay through Codex Desktop between an existing ordinary ChatGPT conversation and an existing DeepSeek Harness (DSH) session. The Whale Studio workspace remains a concept.

## 实测流程 / Tested workflow

![Codex Desktop relays messages between ChatGPT and DSH, and sends user-supplied images to DSH / Codex Desktop 在 ChatGPT 与 DSH 间中转文字并向 DSH 交接用户提供的图片](../assets/interoperability-1-1.svg)

1. **文字 / Text.** Codex 用第一方 `codex-app-tools` 的 `list_threads`、`send_message_to_thread` 和 `read_thread` 查找、投递并回读现有 ChatGPT 会话。DSH 侧使用 `dsh_list_sessions`、`dsh_send_message`、`dsh_read_events` 和 `dsh_wait_session`。002 实测中，DSH 提问经 Codex 送到 ChatGPT，回复经 Codex 回到 DSH。 / Codex uses the first-party conversation tools to find, post to, and read the existing ChatGPT conversation. The DSH bridge lists sessions, sends messages, reads events, and waits for completion. In 002, Codex relayed the DSH question to ChatGPT and returned the answer to DSH.
2. **原生生图 / Native image generation.** Codex 投递生图请求，ChatGPT 接收端确认生成。`read_thread` 即使包含输出也没有取得媒体数据。曾检查的附件视图覆盖调用方当前聊天中保存的附件。 / Codex delivered the image request and the ChatGPT side confirmed generation. `read_thread` yielded no usable media even with outputs included. The attachment view checked in the experiment covered saved attachments in the calling chat.
3. **人工保存与授权 / Manual save and authorization.** 用户从 ChatGPT 保存原图，提供文件路径并授权 Codex 读取与发送。Codex 读取该文件，通过 DSH MCP 的 `dsh_send_message` 在 `images[]` 中提交 Base64 图片。DSH 审图后，Codex 把反馈送回 ChatGPT。003-C 实测验证的是 PNG。 / The user saved the original from ChatGPT, supplied its file location, and authorized Codex to read and send it. Codex sent the base64-encoded image in `images[]` with `dsh_send_message` and relayed DSH's review back to ChatGPT. Experiment 003-C verified PNG.

## 运行限制 / Operational limits

| 限制 / Limit | 当前观察 / Current observation |
| --- | --- |
| 原生图片 / Native images | 自动回读无法获取已生成图片，需人工保存并授权交接。 / Automatic readback yielded no image. The workflow requires a manual save and authorization. |
| Codex 额度 / Codex quota | 每轮的转发、等待、轮询和核对会占用 Codex 推理额度。用户观察到消耗不少，用量未计量，MCP 调用数仅记录操作次数。 / Forwarding, waiting, polling, and verification in each relay round use Codex model capacity. The user noticed substantial usage. Quota consumption was unmeasured, and MCP counts record operations only. |
| 回读延迟 / Readback delay | 002 的 GPT 生成约 9.7 秒，首次完整回读为第 4 次、约 92.6 秒。 / GPT generated its response in about 9.7s. Codex retrieved the full reply on read four at about 92.6s. |
| MCP 加载与队列 / MCP loading and queues | 工具曾未出现在任务目录中，经人工恢复。DSH 定时任务插队时出现等待超时。 / Tools were missing from the task catalog and were restored manually. A scheduled DSH job entered the queue and a wait timed out. |
| 持续稳定性 / Sustained reliability | 长时间运行、连续多轮改图、并发、去重和恢复仍待验证。 / Sustained operation, iterative image revision, concurrency, deduplication, and recovery remain open. |
| 独立接入 / Standalone access | 独立程序对既有 Desktop 宿主中 `codex_app` 的受支持接入仍待验证。006 官方 proxy 在连接层报 Windows 10050，退出码 1。未握手，MCP RPC 调用为 0。 / Supported standalone access to the existing Desktop host's `codex_app` remains unverified. The official proxy returned Windows error 10050 at transport and exited with code 1. No handshake or MCP RPC calls occurred. |

## 后续研究 / Follow-up research

![Proposed local Whale Studio Core with an unresolved connection to existing ChatGPT conversations / 拟议本地协调程序及待研究的 ChatGPT 接入](../assets/whale-studio-core.svg)

拟议的 Whale Studio Core 由本地程序负责消息路由、监听、轮询、调度、状态和附件处理。研究重点是通过受支持的方式获取既有会话的原生图片，以及在无需额外 Codex 推理的情况下中转既有 ChatGPT 会话的消息。目标架构仍处于研究阶段。

The proposed Whale Studio Core would use ordinary local software for routing, event handling, polling, scheduling, state, and attachments. The two research questions are how to retrieve native chat images through supported interfaces and how to relay messages in existing ChatGPT conversations without extra Codex inference. This architecture remains a research proposal.

图为原聊天的静态 SVG，交互控件仅在原聊天中可用。 / The original chat diagrams are displayed as static SVGs. Their chat controls are available in the original conversation.

[路线图 / Roadmap](../ROADMAP.md) · [架构 / Architecture](architecture.md) · [已知问题 / Open questions](known-issues.md)
