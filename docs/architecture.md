# 拟议技术架构 / Proposed architecture

[返回中文首页](../README_CN.md) · [English README](../README.md)

```mermaid
flowchart LR
    UI["Windows 工作台 / Desktop workspace"] --> CORE["本地消息与任务协调 / Local messaging and tasks"]
    CORE --> DB["本地项目资料 / Local project data"]
    CORE --> DSH["DSH adapter"]
    CORE --> CODEX["Codex adapter"]
    CORE -. "待验证 / To verify" .-> GPT["ChatGPT adapter"]
    DSH --> BRIDGE["DSH MCP Bridge"]
    CODEX -.-> SERVER["Codex App Server · candidate"]
    UI -. "人工交接 / Manual handoff" .-> WEB["Official ChatGPT UI"]
```

## 已有原型 / Existing prototype

前期实验通过 DSH MCP Bridge 探索跨客户端通信和会话唤醒。Whale Summoner 是实验中已有的本地插件。它在 Codex 宿主注册了连接检查、会话列表和会话状态三个只读工具。主动唤醒与多轮交流是跨客户端实验中的独立观察项。

The earlier experiments used the DSH MCP Bridge to explore cross-client messaging and session wake-up. Whale Summoner is the existing local plugin from that work. It registered three read-only tools in the Codex host for connection checks, session listing, and session status. Wake-up and multi-turn exchanges were separate observations from the cross-client experiments.

## 拟议设计 / Proposed design

| 组件 / Component | 中文 | English |
| --- | --- | --- |
| 工作台 / Workspace | 显示独立会话、联合群聊、项目文件和任务状态。 | Show individual chats, joint chats, project files, and task status. |
| 本地协调层 / Local coordination | 把消息和任务送到目标适配器，并记录上下文、状态与结果。 | Route messages and tasks to the selected adapter and track context, status, and results. |
| 客户端适配器 / Client adapters | DSH 优先验证已有会话。Codex 评估 App Server。ChatGPT 待验证官方授权范围后再决定。 | Prioritize existing DSH sessions, evaluate the Codex App Server, and decide on ChatGPT after verifying supported authorization. |
| 本地项目数据 / Local project data | 存放项目选择共享的文件、任务和上下文，从工作台按需交接。 | Store the files, tasks, and context selected for sharing within a project. |

项目数据默认保留在本地。交给某个助手的内容仍遵循该客户端的处理方式。拟议权限设计区分查看状态、向会话发送消息以及执行任务。

Project data stays local by default. Content handed to an assistant follows that client's data handling. The proposed permission model distinguishes reading status, sending a session message, and running a task.

## 互通方案 1.1 实测链路 / Tested Plan 1.1 relay

Codex Desktop 通过第一方会话工具投递和回读既有 ChatGPT 聊天，通过 DSH MCP Bridge 与既有 DSH 会话交换内容。原生图片由用户从 ChatGPT 保存并授权交接，Codex 再通过 `images[]` 投递。现有流程由 Codex 调度，并占用 Codex 额度。

Codex Desktop posts to and reads an existing ChatGPT conversation with first-party conversation tools. It exchanges messages with an existing DSH session through the DSH MCP Bridge. The user saves the native image and authorizes access before Codex sends it using `images[]`. Codex coordinates the relay and uses model quota.

## Whale Studio Core 研究方向 / Whale Studio Core research

未来的本地 Core 负责路由、监听、队列、附件和状态。通过受支持的接口接入既有 ChatGPT 会话仍是前提。实验 006 在传输层中止，详情见实测报告。

A proposed local Core would handle routing, events, queues, attachments, and state. It still needs a supported connection to existing ChatGPT conversations. Experiment 006 stopped at the transport layer.

[方案与流程图 / Plan and diagrams](interoperability-plan-1-1.md) · [实测记录 / Reported results](test-results.md)
