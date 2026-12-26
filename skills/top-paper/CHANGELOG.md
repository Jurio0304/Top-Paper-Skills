# Changelog

## v1.1.0

2026-12-26

**Method figure palettes and English prompts**

- Once the design is clear, compare two or three options from [10 multicolor palettes](https://github.com/Jurio0304/Top-Paper-Skills/blob/v1.1.0/skills/top-paper/assets/method-palettes.png). Seven come from individual paper figures and three from CARTOColors. The offline preview shows the same matrix and feature groups in each palette.
- For color-only edits, keep the approved layout, matrix values, equations, labels and connections. Use consistent colors to track the same groups across views.
- Discuss the figure in your language. All prompts sent to the image model use English, including edits and retries.

---

**方法图配色与英文绘图提示词**

- 先确定方法表达和构图，再按需从 [10 套多色调色盘](https://github.com/Jurio0304/Top-Paper-Skills/blob/v1.1.0/skills/top-paper/references/method-palettes.md)中选两三套对比。7 套取自论文原图，3 套选自 CARTOColors。离线预览工具可用同一组矩阵和特征块展示配色效果。
- 只换色时保留已确认的布局、矩阵数值、公式、标注和连线。同一组对象在不同视图中沿用同一种颜色，方便读者追踪对应关系。
- 讨论沿用你的语言，发给绘图模型的首稿、修图和重试提示词全部使用英文。

## v1.0.0

2026-12-26

**First stable release.** When you use `top-paper`, it checks GitHub for updates at most once every seven days by default. You get one reminder per new version. Upgrades run only on request.

The existing ten-stage workflow covers research questions, experiments, bilingual drafting and submission. For Figure 1, you and the assistant agree on the design before independent designers draw complete alternatives with `imagegen`.

**Already installed?** Send this request to your assistant once to enable reminders.

> Update my installed `top-paper` skill to the latest stable release from https://github.com/Jurio0304/Top-Paper-Skills, preserve my local customizations and summarize what changed.

---

**首个稳定版。** 使用 `top-paper` 时，技能默认每七天最多检查一次 GitHub 更新，每个新版本只提醒一次。你提出升级要求后，助手才会更新本地安装。

原有的十阶段写作流程涵盖选题、实验设计、双语起草和投稿。设计 Figure 1 时，你先和助手敲定方案，再由独立设计子代理用 `imagegen` 分别绘制完整备选图。

**已安装旧版的用户**可以把下面这句话发给助手，升级一次即可启用提醒。

> 请将我已安装的 `top-paper` 更新到 https://github.com/Jurio0304/Top-Paper-Skills 的最新稳定版，保留本地自定义修改，并概括本次更新内容。
