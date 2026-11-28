# 实测记录 / Reported test results

[返回中文首页](../README_CN.md) · [English README](../README.md)

以下根据前期协作对话中的实测和开发报告整理。本次发布整理未重跑集成测试。前期工作记录中有两次 DSH 消息投递和后续讨论的记录。公开报告保留结论与验证范围。

This summary records the observations reported in the earlier collaboration discussion. No integration test was rerun for this publication. Earlier Work records show two completed DSH message sends and report a follow-up exchange. This report summarizes the observations and their scope.

| 检查项 / Check | 记录结果 / Reported outcome |
| --- | --- |
| Codex 与 DSH 通信 / Messaging | 报告成功。 / Reported successful. |
| 主动唤醒 / Session wake-up | 实验报告成功唤醒目标会话。 / The experiment reported a successful wake-up of the target session. |
| 多轮交流 / Multi-turn exchange | 报告观察到连续多轮交流。轮数和成功率未披露。 / Multiple turns were reported. Turn counts and success rates were unavailable. |
| Whale Summoner v0.1.1 在 Codex 宿主 / Codex host | 报告为就绪，并注册了三个只读工具。 / Reported ready with three read-only tools registered. |
| Work 任务 / Work tasks | 当时未获得对应工具。 / The tested Work tasks did not expose the corresponding tools. |
| 普通 ChatGPT / Ordinary ChatGPT | 插件接入当时未通过。 / Plugin integration was not demonstrated in the tested setup. |

报告中的工具名 / Reported tool names

- `whale_check_connection`
- `whale_list_sessions`
- `whale_get_session_status`

后续复核可使用临时测试会话，分别记录工具发现、单次调用、唤醒与多轮交接的结果。

A follow-up run can use disposable test sessions and record tool discovery, a single tool call, wake-up, and multi-turn handoff separately.

## 2026-11-28 · 互通方案 1.1 / Interoperability Plan 1.1

本节按三方研究总表编号。公开版资料也把 DSH 桥连通性自测称作「001」。该桥接预检（1.2.0）记录了初始化、27 个工具、10 个可列会话及健康检查通过。总表中的 001 验证的是 Codex 与普通 ChatGPT 的文字往返。

This section uses the IDs from the three-way research summary. The public notes also call the DSH bridge smoke test “001.” That separate bridge preflight on version 1.2.0 reported initialization, 27 tools, 10 visible sessions, and a passing health check. In the table below, 001 refers to the Codex–ChatGPT text round trip.

| 实验 / Experiment | 结果 / Status | 观察 / Observation |
| --- | --- | --- |
| 001 · 既有 ChatGPT 会话文字往返 / Existing ChatGPT text round trip | PASS | 投递到既有普通 ChatGPT 会话，初次连续五次回读未看到新增回复，后续只读核验看到消息和回复。 / Delivery used an existing ordinary ChatGPT chat. The first five reads missed the new reply. A later read-only check retrieved the delivered message and reply. |
| 002 · 三方文字闭环 / Three-way text round trip | PASS | 3 分 25 秒，19 次 MCP 调用（7 + 9 + 3），3 次投递，0 次重发，0 次人工消息中转。 / 3m 25s, 19 MCP calls (7 + 9 + 3), three deliveries, zero resends, and zero manual message relays. |
| 003 · 原生生图与回读 / Native generation and readback | PARTIAL | 请求投递成功，ChatGPT 接收端确认实际生图。5 次回读至约 134 秒仍无可用图片或媒体数据。 / The prompt arrived and the ChatGPT side confirmed image generation. Five reads through about 134s yielded no usable image or media data. |
| 003-B · 原生媒体获取 / Native media retrieval | BLOCKED | `includeOutputs: true` 仍未返回目标图像字节、媒体块、附件标识或下载链接。 / `includeOutputs: true` still yielded no image bytes, media block, attachment identifier, or download link. |
| 003-C · 图片交接和审图 / Image handoff and review | PASS · 半自动 / semi-automated | 用户保存并授权交接，DSH 收图并完成视觉审稿，反馈回到 ChatGPT。 / The user saved the image and authorized the handoff. DSH received and reviewed it, and the review made it back to ChatGPT. |
| 004 · 多轮改图与复审 / Iterative revision and review | 未执行 / Not run | 计划验证生成、审图、修改和复审的闭环。 / Planned loop for generation, review, revision, and a second review. |
| 005 · 独立本地程序中转 / Standalone local relay | PARTIAL | DSH 机械通信可由本地程序承担。公开 App Server 协议列有 MCP 调用，既有 Desktop 聊天所属宿主的外部接入仍未验证。 / A local program can handle mechanical DSH communication. The published App Server protocol lists MCP calls. External access to the host of the existing Desktop chats remains unverified. |
| 006 · 独立直调 ChatGPT 会话工具 / Direct external access to chat tools | BLOCKED | 官方 proxy 一次连接尝试在传输层返回 Windows 10050，退出码 1。JSON-RPC 握手未完成，两种 MCP RPC 调用均为 0。 / One official proxy attempt failed at the transport layer with Windows error 10050 and exit code 1. No JSON-RPC handshake completed and neither MCP RPC was called. |

### 002 · 时间与成本 / Timing and cost

GPT 约 9.7 秒完成生成，Codex 第 4 次回读在约 92.6 秒取得完整回复。DSH 生成问题用时约 52.3 秒，确认用时约 5.9 秒。实验期间记录到 MCP 工具加载异常、DSH 定时任务插队和一次等待超时。0 次人工中转统计的是消息交接，实验曾由用户手动恢复 MCP 工具。19 次 MCP 调用是操作次数，实际额度用量未计量。

GPT generated its response in about 9.7s. Codex retrieved the full response on the fourth read at about 92.6s. DSH took about 52.3s to produce its question and 5.9s to confirm receipt. The run recorded an MCP loading problem, a scheduled DSH job entering the queue, and a wait timeout. Zero manual relays counts message handoffs. The user manually restored tool availability during the experiment. MCP call counts measure operations, and quota consumption was unmeasured.

### 003-C · 图片核验 / Image verification

- PNG · 1254 × 1254 · 1,247,782 字节 / bytes
- SHA-256 `c822e9f4c2c676413ba9aaa205cbb72886edb7cd8e63efbed313cb1c08164b3d`
- 9 次 MCP 调用，1 次发图和 1 次反馈转发。第 3 次回读在约 75 秒取得 ChatGPT 的确认。 / Nine MCP calls, one image delivery, and one review relay. The third read retrieved ChatGPT's confirmation at about 75s.
- DSH 识别了主体、主色、背景和关键特征，个别视觉细节的计数有偏差。原图为个人素材。 / DSH identified the subject, main colors, background, and prominent details, with some detail-count discrepancies. The original is personal material.

### 006 · 直调范围 / Scope of the external probe

`mcpServerStatus/list`、`mcpServer/tool/call` 和 `turn/start` 均为 0 次。结论限于这台 Windows Desktop 所用宿主和已测试的外部连接路径。

Counts were zero for `mcpServerStatus/list`, `mcpServer/tool/call`, and `turn/start`. The result applies to the host and external connection path tested on that Windows Desktop installation.

[互通方案 1.1 / Interoperability Plan 1.1](interoperability-plan-1-1.md)
