# 开发路线图 / Roadmap

[返回中文首页](README_CN.md) · [English README](README.md)

| 阶段 / Phase | 中文 | English |
| --- | --- | --- |
| 0 · 技术验证 / Feasibility | 前期记录已覆盖 DSH 与 Codex 通信、唤醒、多轮交流和插件注册。Work 工具可见性待查。 | Initial experiments covered DSH–Codex messaging, wake-up, multi-turn exchange, and plugin registration. Work tool visibility remains open. |
| 1 · Windows 原型 / Prototype | 保留 DSH 原会话，提供 DSH 和 Codex 的独立聊天、联合群聊、任务分配与状态。 | Preserve DSH sessions and build individual DSH and Codex chats, joint chat, task assignment, and status tracking. |
| 2 · ChatGPT 接入 / Integration | 评估官方授权途径与实际权限。先验证独立聊天，再探索三方通信。保留官方页面人工交接的方案。 | Evaluate supported authorization and verify its scope. Start with independent chat, then explore three-way messaging. Retain a manual handoff through the official ChatGPT UI. |
| 3 · 创作工作台 / Creative workspace | 加入项目文件共享、绘图任务、创作流水线和本地项目记忆。 | Add shared project files, illustration tasks, creative workflows, and local project memory. |
| 4 · 扩展 / Extensions | 完善适配器、权限设计和文档。评估公开发布，远程功能仅作为可选方向。 | Refine adapters, permissions, and documentation. Evaluate public release separately. Treat remote access as an optional direction. |

原型首轮验收目标是通过工作台选择已有 DSH 会话、向指定助手分派任务，并看到结果回到同一项目。验收时需明确记录消息由谁发出、传递到哪里，以及失败发生在哪一步。

The first prototype should let a user select an existing DSH session, assign a task to a chosen assistant, and see the result return to the same project. Verification should record who sent the message, where it went, and which step failed if delivery breaks.
