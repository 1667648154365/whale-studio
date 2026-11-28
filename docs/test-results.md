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
