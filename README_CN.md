# 🐳 Whale Studio 鲸鱼工作室

**让 AI 成为彼此的同事。**

**早期研究 / 讨论项目 · Early Research / Discussion Project** · [English](README.md)

Whale Studio 是一个处于早期研究阶段的本地优先桌面工作台构想。它希望把 ChatGPT、DeepSeek Harness（DSH）和 Codex 带进同一个项目，让它们在各自的会话里聊天、协作、绘图和交接任务。

## 快速验证

Whale Studio 仍处于早期研究与讨论阶段，桌面工作台仍是概念设计。这个脚本验证早期实验所用的本地 DSH 桥接链路。接续普通 ChatGPT 或 ChatGPT Plus 的现有对话、调用原生生图并自动回传图片，仍是未解决的研究问题。详见[路线图](ROADMAP.md)。

需要 Python 3.10 或更新版本。启动 DSH，启用 [DSH MCP Bridge](https://github.com/google-q-dot/dsh-mcp-bridge) 宿主插件，并确保至少有一个可见会话。进入本仓库目录，运行[验证脚本](scripts/verify_bridge.py)：

```bash
python scripts/verify_bridge.py
```

默认执行只读检查，包括检查桥接服务、完成 MCP 握手、列出工具和统计可见会话。这个流程不会向会话发消息，也不消耗模型 token。验证成功时，最后一行会显示 `RESULT: OK`。

如需验证一次真实往返，把 `SESSION_ID` 换成你自己控制的会话 ID：

```bash
python scripts/verify_bridge.py --send --session SESSION_ID
```

这会向目标会话排入一条真实消息，可能唤醒会话，会消耗模型 token，并留下会话记录。脚本会检查助手回复和历史记录里是否出现同一个随机标记。如果超时或需要人工输入，请先到 DSH 桌面端核对再重试，因为消息可能已经入队。如果使用 `--text` 自定义消息，请使用不含敏感信息的文本。

[MIT 许可证](LICENSE)覆盖 Whale Studio 自有内容。第三方项目及材料沿用各自的原有授权。

## 概念界面

![Whale Studio 概念工作台，左侧为项目和独立会话，中间为漫画群聊，右侧为待审批任务和项目素材](assets/ui-concept.svg)

*UI Concept · 概念设计。界面里的会话、文件与审批状态均为示意。*

## 功能规划

| 功能 | 计划中的体验 |
| --- | --- |
| 独立聊天和多 AI 群聊 | 为 ChatGPT、DSH 和 Codex 保留独立聊天窗口。在群聊里按需邀请参与者，由适配器在支持时回到原会话并保留角色身份。 |
| 主动唤醒和自主讨论 | 允许 AI 在获准的项目范围内唤醒同伴、交接任务和展开有限轮次的讨论。用户可以随时暂停。 |
| 项目工作区 | 为小说、漫画、软件开发保存各自的项目文件、素材与讨论。 |
| GPT 绘图中心 | 在项目内组织绘图请求、草图及版本，研究受支持的 ChatGPT 绘图入口和 API 方案。 |
| 任务调度和人工审批 | 查看排队、运行、待审批与完成状态，由用户审批对外或敏感操作。 |
| 本地知识库与共享记忆 | 将项目资料和共享记忆存放在本地，按工作区控制 AI 可读取的内容。 |
| 自定义角色与扩展 | 支持头像、昵称、插件和客户端适配器。远程功能暂时只预留接口。 |

## 协作架构

![Whale Studio 架构图，包含工作台、调度、三种客户端适配器及本地工作区](assets/architecture.svg)

工作台通过消息总线和任务调度器路由任务。经过授权后，适配器将消息投递到目标会话，回传状态和产物供用户查看。项目文件和共享记忆由本地工作区管理。图中的 ChatGPT 授权方案仍待验证。

## 技术验证与路线图

**互通方案 1.1 · 2026 年 11 月 28 日**

| 通过 | 部分通过 | 阻塞 | 未执行 |
| :---: | :---: | :---: | :---: |
| **3** | **2** | **2** | **1** |

| 已实测的中转链路 | 拟议的 Whale Studio Core |
| :---: | :---: |
| ![ChatGPT 和 DSH 通过 Codex Desktop 交换文字，Codex 还可把用户提供的图片作为附件发给 DSH](assets/interoperability-1-1.svg) | ![拟议的 Whale Studio Core 负责本地消息路由、调度和附件处理，虚线标示待研究的 ChatGPT 接口](assets/whale-studio-core.svg) |

*GitHub 以静态图片展示原聊天中的图。原聊天里的交互控件仅能在聊天中使用。*

- **文字闭环通过。** DSH → Codex → 既有 ChatGPT 会话 → Codex → DSH 全程 3 分 25 秒，调用 MCP 19 次，投递 3 次、重发 0 次、人工消息中转 0 次。
- **图片回传半自动通过。** 用户手动保存 ChatGPT 原生图片，提供文件位置并授权读取。Codex 用 `images[]` 把图片发给 DSH，并将审稿反馈发回 ChatGPT。原生图片自动获取仍待研究。
- **中转占用 Codex 额度。** 转发、等待和反复回读会消耗 Codex 模型额度。用户观察到用量不少，本轮未计量。独立程序接续既有 ChatGPT 会话的受支持入口仍待验证。

[互通方案 1.1](docs/interoperability-plan-1-1.md) · [实测报告](docs/test-results.md) · [路线图](ROADMAP.md)

## 参考项目

这些项目和文档用于设计调研。表中用途均是拟参考方向。

| 参考 | 在 Whale Studio 中的研究方向 |
| --- | --- |
| [DSH MCP Bridge](https://github.com/google-q-dot/dsh-mcp-bridge) | 主动唤醒、向运行中的 DSH 原会话传递消息 |
| [Agent HUD](https://github.com/jazzenchen/agent-hud-open) | 跨 AI 通知、会话状态与异步协作体验 |
| [Ekko Studio](https://github.com/EKKOLearnAI/ekko-studio) | 统一聊天界面和多 AI 工作台交互 |
| [Codex App Server](https://learn.chatgpt.com/docs/app-server) | Codex 本地会话与任务执行接口 |
| [Sign in with ChatGPT](https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations) | 官方账号授权的应用资格和预览限制 |
| [OpenAI Image API](https://developers.openai.com/api/docs/guides/image-generation) | 自动化绘图备选接口 |

## 天马星空的幻想与社区讨论

如果大肥鱼能把绘图需求和参考图交给现有 ChatGPT 聊天，指导多轮修改，再把每轮图片取回来，会是什么样子？方案 1.1 已验证在既有会话里投递消息、触发原生生图，并经人工保存交接图片。参考图输入、独立访问原会话记忆和自动回传仍待研究。独立计费的 Image API 是备选研究方向。详见[天马星空的幻想](docs/blue-sky-ideas.md)。

欢迎用 Issue 分享可复现的发现，用 Discussion 交流设计构想、开放问题和官方支持的接入线索。请注明测试环境和验证到了哪一步。

[功能规划](docs/features.md) · [路线图](ROADMAP.md) · [架构](docs/architecture.md) · [研究参考](docs/references.md) · [实测报告](docs/test-results.md) · [已知问题](docs/known-issues.md) · [开发日记](docs/development-diary.md)

## 项目诞生故事

一位小说作者做 Q 版漫画时，冒出了一个朴素的愿望：让大肥鱼和 GPT 一起画漫画，自己少做几次复制粘贴。从想让大肥鱼把绘画任务交给 GPT，到试着让 Codex 和 DSH 在各自的会话里互相唤醒，Whale Studio 的点子就这么长出来了。
