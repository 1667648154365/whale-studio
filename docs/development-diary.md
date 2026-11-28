# 开发日记 / Development diary

[返回中文首页](../README_CN.md) · [English README](../README.md)

## 从 Q 版漫画开始

开始只是想画一篇 Q 版漫画。聊着聊着冒出了让大肥鱼把绘画任务交给 GPT 的点子。 真要一起干活，每条消息却还得自己转发。于是，一个创作时的小麻烦变成了一个技术问题：能不能让两个助手在各自原来的会话里接上话？

前期实验先研究跨客户端通信，接着记录了 Codex 与 DSH 的主动唤醒和多轮交流。Whale Summoner 随后成为这段探索中的私人本地插件，在 Codex 宿主提供连接和会话状态的只读观察能力。由此有了鲸鱼工作室的构想：把会话、文件和任务放进同一个工作台，让几个助手能成为一起做事的同事。

至于第一位提交 PR 的神秘大佬，目前还是这个故事里最好笑的预告。

## It started with a chibi comic

The plan was to make a chibi comic. Somewhere along the way came the idea of asking DSH to hand off the drawing to GPT. Working together still meant forwarding every message by hand. That small hassle raised a technical question. Could two assistants pick up a conversation while staying in their existing sessions?

The first experiments explored cross-client messaging and reported successful wake-up and multi-turn exchanges between Codex and DSH. Whale Summoner grew out of that work as a private local plugin that provided read-only connection and session information in the Codex host. Then came the idea for Whale Studio, a shared workspace where assistants could work together across conversations, files, and tasks.

As for the mysterious developer who submits the first pull request, that part is still a running joke.

## 2026-11-28 · 第一次三方文字闭环 / First three-way text round trip

DSH 提问、ChatGPT 作答，Codex 将文字来回送到原有会话。整个消息闭环无需人工传话。随后，用户在 ChatGPT 保存小鲸鱼图片并授权交接，DSH 对图像提出修改意见，Codex 将审稿反馈送回 ChatGPT。

DSH asked a question, ChatGPT answered, and Codex relayed the text between the existing conversations without manual message forwarding. The user then saved the whale image in ChatGPT and authorized the handoff. DSH reviewed the image, and Codex relayed the feedback to ChatGPT.

实验验证了文字中转和半自动审图。团队接下来要比较多轮协作中的实际操作负担、额度消耗和恢复成本。[互通方案 1.1](interoperability-plan-1-1.md)

The experiments demonstrated text relay and semi-automated visual review. The next research step is to compare hands-on effort, quota usage, and recovery cost over multiple rounds. [Interoperability Plan 1.1](interoperability-plan-1-1.md)
