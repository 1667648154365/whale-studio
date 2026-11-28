# 天马星空的幻想 / Blue-sky ideas

[中文首页](../README_CN.md) · [English README](../README.md)

## 天马星空的幻想

想象一下，经用户同意，大肥鱼（DSH）主动把绘图需求、角色设定和选定的参考图交给普通 ChatGPT 的现有聊天。ChatGPT 生成初稿后把图片回传给大肥鱼。大肥鱼看完初稿给出修改意见，指导 ChatGPT 继续调整，并将每轮图片交回项目供用户查看。用户决定共享哪些素材、何时停止以及采用哪一版。

[互通方案 1.1](interoperability-plan-1-1.md) 已验证既有会话的文字往返、原生生图触发，以及由用户保存图片后交给 DSH 审稿。自动获取图片、把参考图发进既有 ChatGPT、连续多轮改图，以及独立程序访问原会话上下文，仍是研究方向。[OpenAI Image API](https://developers.openai.com/api/docs/guides/image-generation) 是可以单独研究的备选，其[用量由 API 平台独立计费](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform)。这个构想没有实现承诺。

欢迎在 Issue 或 Discussion 分享可复现的最小示例、官方支持的接入路线或你测试过的限制。请注明平台、版本和验证到哪一步，并用虚构素材演示。可以从一个小问题开始，例如如何通过官方接口把一张已获授权的参考图交给现有聊天。

## Blue-sky ideas

With the user's approval, DSH could initiate an illustration request in an existing, ordinary ChatGPT conversation and send along a brief, character notes, and selected reference images. ChatGPT could generate a draft and return the image to DSH for review. DSH could guide several rounds of revision and bring each image back into the project. The user would choose which material to share, when to stop, and which version to keep.

[Interoperability Plan 1.1](interoperability-plan-1-1.md) demonstrated a text round trip in existing conversations, a native image-generation request, and DSH review after a manual save. Automatic image retrieval, reference-image input to the existing ChatGPT chat, iterative revision, and standalone access to existing chat context remain open. The [OpenAI Image API](https://developers.openai.com/api/docs/guides/image-generation) is a research alternative with [separate API billing](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform). This idea carries no implementation commitment.

Share a minimal reproducible example, an officially supported integration path, or a limitation you've verified in an Issue or Discussion. Include the platform, version, and which step you verified, using fictional sample material. A useful starting question is how an official interface could pass a user-approved reference image into an existing conversation.
