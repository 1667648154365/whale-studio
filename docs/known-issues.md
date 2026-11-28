# 未解决问题 / Open questions

[返回中文首页](../README_CN.md) · [English README](../README.md)

| 问题 / Question | 已知情况与下一步 / Evidence and next check |
| --- | --- |
| Work 工具可见性 / Work tool visibility | 同期记录显示 Codex 宿主已注册插件工具，Work 任务未获得对应工具。原因未知。可逐项比对宿主的注册状态和任务的工具发现结果。 / The Codex host reportedly registered the tools, while the Work task did not expose them. The cause remains unknown. Compare host registration and task-side discovery. |
| 普通 ChatGPT 的既有会话 / Existing ChatGPT conversations | Codex Desktop 已在既有会话投递并回读文字。独立软件的官方接入，以及单独读取长期记忆与项目资料的能力，仍待验证。 / Codex Desktop demonstrated text delivery and readback in an existing chat. Supported standalone access and separate access to long-term memory and project data remain open. |
| Plus 原生生图 / Native image generation under Plus | 原生生图触发已由接收端确认，当前回读未返回可用媒体。用户可在 ChatGPT 官方界面保存并授权 Codex 通过 DSH `images[]` 发图。 / The ChatGPT side confirmed native generation, and the tested read path returned no usable media. The user can save the image in the official ChatGPT UI and authorize Codex to send it through DSH `images[]`. |
| 跨客户端协作稳定性 / Cross-client reliability | 已有唤醒和多轮交流的成功报告。重试、超时和连续运行仍缺少可比较的测试数据。 / Wake-up and multi-turn exchanges were reported. Comparable data on retries, timeouts, and sustained operation are still needed. |
| 回读延迟 / Readback latency | 002 在第 4 次回读才获取回复。需要测量可见性延迟、轮询间隔和超时后的投递状态。 / Experiment 002 retrieved the response on the fourth read. Measure visibility lag, polling intervals, and delivery state after timeouts. |
| 队列干扰 / Queue contention | DSH 定时任务插队并出现等待超时。需要验证事件关联、去重、排队隔离和恢复。 / A scheduled DSH job entered the queue and a wait timed out. Validate event correlation, deduplication, queue isolation, and recovery. |
| 中转额度 / Relay quota | 转发、等待和轮询会占用 Codex 额度，用户观察到消耗不少，实际用量未计量。 / Forwarding, waiting, and polling use Codex quota. The user noticed substantial usage, and actual consumption was unmeasured. |
| 独立中转入口 / Standalone relay | 006 官方 proxy 在传输层失败，未握手、未调用 MCP RPC。需要验证能否通过受支持入口访问既有 Desktop 宿主，交由普通程序处理中转。 / The official proxy failed at transport in experiment 006, before handshake or MCP RPCs. A supported route to the existing Desktop host is still needed for a programmatic relay. |

平台能力按实测与前期调研状态记录。实际接入前需核对当时的官方文档与测试结果。

Platform capabilities are recorded as they stood in the project discussion. Check the official documentation and test results before implementing an integration.

[互通方案 1.1 / Interoperability Plan 1.1](interoperability-plan-1-1.md) · [实测记录 / Reported results](test-results.md)
