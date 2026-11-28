# 开发路线图 / Roadmap

[返回中文首页](README_CN.md) · [English README](README.md)

| 阶段 / Phase | 中文 | English |
| --- | --- | --- |
| 0 · 技术验证 / Feasibility | 前期已记录 DSH 与 Codex 通信、唤醒、多轮交流和插件注册。方案 1.1 进一步验证三方文字闭环和半自动图片交接。继续验证 Work 工具可见性、回读延迟、去重、超时和队列隔离。 | Earlier work reported DSH–Codex messaging, wake-up, multi-turn exchanges, and plugin registration. Plan 1.1 demonstrated a three-way text round trip and semi-automated image handoff. Follow-up work covers Work tool visibility, readback latency, deduplication, timeouts, and queue isolation. |
| 1 · Windows 原型 / Prototype | 保留 DSH 原会话，提供 DSH 和 Codex 的独立聊天、联合群聊、任务分配与状态。 | Preserve DSH sessions and build individual DSH and Codex chats, joint chat, task assignment, and status tracking. |
| 2 · ChatGPT 接入 / Integration | 研究受支持的既有会话独立接入和原生图片获取，验证授权范围。保留在官方界面保存图片的流程。 | Research supported standalone access to existing chats and native image retrieval. Verify authorization scope and retain the official UI save workflow. |
| 3 · 创作工作台 / Creative workspace | 加入项目文件共享、绘图任务、创作流水线和本地项目记忆。 | Add shared project files, illustration tasks, creative workflows, and local project memory. |
| 4 · 扩展 / Extensions | 完善适配器、权限设计和文档。评估公开发布，远程功能仅作为可选方向。 | Refine adapters, permissions, and documentation. Evaluate public release separately. Treat remote access as an optional direction. |

原型首轮验收目标是通过工作台选择已有 DSH 会话、向指定助手分派任务，并看到结果回到同一项目。验收时需明确记录消息由谁发出、传递到哪里，以及失败发生在哪一步。

The first prototype should let a user select an existing DSH session, assign a task to a chosen assistant, and see the result return to the same project. Verification should record who sent the message, where it went, and which step failed if delivery breaks.

## 下一阶段研究 / Next research steps

- **减少中转推理开销 / Reduce relay inference.** 先验证受支持的独立接入，再研究用本地程序承担路由、事件监听、轮询、去重和附件处理。 / Verify supported standalone access, then explore local software for routing, event handling, polling, deduplication, and attachments.
- **验证真实创作流程 / Test a representative creative workflow.** 在授权的测试会话中执行 004 多轮审稿，对比人工操作次数、耗时、额度用量、产出质量及失败恢复。 / Run experiment 004 in authorized test conversations and compare manual interventions, elapsed time, quota usage, output quality, and recovery.

[互通方案 1.1 / Interoperability Plan 1.1](docs/interoperability-plan-1-1.md) · [实测记录 / Reported results](docs/test-results.md)
