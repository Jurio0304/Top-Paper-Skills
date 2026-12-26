<p align="center">
  <img src="assets/top-paper-skills-cover.png" alt="Top-Paper-Skills 封面，研究者和 AI 助手在蓝色小岛上把想法、实验和图表整理成论文。" width="880">
</p>

<h1 align="center">Top-Paper-Skills</h1>

<p align="center"><strong>我把与 AI 协作完成科研论文的大量工作流案例蒸馏成了一套即插即用的 Skills。</strong></p>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong> · <a href="#从任意阶段开始写作">写作阶段</a> · <a href="#安装">安装</a> · <a href="#更新">更新</a> · <a href="#三个常用请求">常用请求</a> · <a href="skills/top-paper/references/prompts.zh-CN.md">中文提示词</a></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-28613c" alt="MIT License"></a>
  <a href="skills/top-paper/SKILL.md"><img src="https://img.shields.io/badge/Codex-Skill-245b78" alt="Codex Skill"></a>
  <a href="#安装"><img src="https://img.shields.io/badge/Claude_Code-Setup-b05b37" alt="Claude Code 安装"></a>
  <a href="https://github.com/Jurio0304/Top-Paper-Skills/stargazers"><img src="https://img.shields.io/github/stars/Jurio0304/Top-Paper-Skills?style=social" alt="GitHub Stars"></a>
  <a href="https://github.com/Jurio0304/Top-Paper-Skills/forks"><img src="https://img.shields.io/github/forks/Jurio0304/Top-Paper-Skills?style=social" alt="GitHub Forks"></a>
</p>

---

## 怎样把一个科研项目写成一篇高水平论文？

实验做完了，手里有代码、结果表和几十张分析图。写方法时，每个模块都能讲上半页。可轮到写引言，我常常要先想清楚一个问题。**如果把方法名和性能数字都拿掉，这项研究还留下了什么值得别人记住的想法？**

我通常让 Codex 选一个具体样本，分别走一遍已有方法和我们的实现，找出两者做出不同决策的那一步。再把这一步放回真实场景，追问它解决了什么困难、哪组实验能检验这个解释。`$top-paper` 就从这里开始，帮你提炼研究动机、设计关键对照，再把同一个思想讲进引言、方法图和结果图。

## 从任意阶段开始写作

只需安装一个技能 `top-paper`。告诉它你手里有哪些材料、现在想完成什么，就可以从下面任意一个阶段开始。

| 阶段 | 你正在做的决定 | 可以拿到的成果 |
|---|---|---|
| [01 选题与查新](skills/top-paper/references/stages/01-question.md) | 前作做完了，下一篇还有什么独立问题？ | 最近邻原文依据、可复用资产、值得验证的差异与转向条件 |
| [02 设计实验](skills/top-paper/references/stages/02-experiments.md) | 只够跑一组实验，哪个对照最能区分两种解释？ | 可复用结果、固定项、预期分歧、分工与执行单 |
| [03 核对证据](skills/top-paper/references/stages/03-evidence.md) | 代码、结果表和旧稿对不上，哪些话还能写？ | 实际运行的代码、比较条件、统计单位、反例和可用表述 |
| [04 交接写作](skills/top-paper/references/stages/04-handoff.md) | 下一个助手看不到本地仓库，怎样接着写？ | 可离线使用的章节材料、已确认内容、待核项和下一轮提示 |
| [05 主线与布局](skills/top-paper/references/stages/05-story.md) | 一堆实验里，什么值得放在第一页？ | 动机与核心洞察、候选主线比较、正文与附录分工 |
| [06 分节起草](skills/top-paper/references/stages/06-draft.md) | 方法和结果确定后，怎样组织整篇论文？ | 英文正文、按段对应的中文核对稿或可合入的 LaTeX |
| [07 图表与附录](skills/top-paper/references/stages/07-figures-appendix.md) | 怎样画清方法的关键一步，让读者看懂实验对照？ | 多版完整的主方法图、可编辑 PPT、数据图、附表与推导 |
| [08 精修与合稿](skills/top-paper/references/stages/08-edit.md) | 新结果改了排名，哪些地方需要跟着改？ | 局部替换稿、更新后的比较、篇幅与引用检查 |
| [09 模拟审稿](skills/top-paper/references/stages/09-review.md) | 读者没找到证据，还是论文本身缺对照？ | 独立阅读意见、技术核验、按影响排序的具体修改 |
| [10 投稿与返修](skills/top-paper/references/stages/10-delivery.md) | 清稿、带修改稿、附录和实际承诺是否一致？ | 按轮次整理的交付清单、落实位置和待办事项 |

## 我和 AI 协作写论文的经历

回看三篇论文的版本记录，从已有方法和实验结果出发，每篇集中写作、制图和合稿大约用了 **两周半到一个月**。

| 论文 | 大致用时 | 写作过程 |
|---|---:|---|
| Paper 1 | 约 19 天 | 从初稿和结果表出发，核对引用，重画方法图，逐章整理附录，导出正文和补充材料。 |
| Paper 2 | 约 17 天 | 先定论文主线和大纲，再逐节写英文正文、用中文核对，最后补齐推导、训练细节和图表。 |
| Paper 3 | 约 32 天 | 从第一批分析图中提炼主线，挑选正文和附录用图，按实际栏宽试排，再完善方法说明与补充材料。 |

以上天数根据各篇首尾两个存档节点估算，前期选题、方法开发和长期实验另计。

写这三篇论文时，我都会先让能读仓库的助手按章节整理公式、结果、图表和适用条件，再把材料交给写作助手。即使中途换了对话，也能从已经确认的段落接着写。[写作交接单](skills/top-paper/assets/handoff.md)

## 安装

### 方式一 · 让 AI 帮你安装（推荐）

在论文工作区打开 Codex 或 Claude Code，直接发送下面这句话。

> 请帮我把 https://github.com/Jurio0304/Top-Paper-Skills 里的 `skills/top-paper` 完整安装到当前项目，按我正在用的客户端选择技能目录。已有安装请保留。完成后告诉我怎么调用，并给我一个例子。

### 方式二 · 手动安装

在论文工作区根目录克隆项目，已有本地副本可跳过这一步。

```sh
git clone https://github.com/Jurio0304/Top-Paper-Skills.git
```

只需安装其中的 `skills/top-paper/`，保留它下面的指南和模板。在**论文工作区根目录**运行以下命令。项目若存放在别处，将 `src` 改为对应的绝对路径。

- **Codex** 使用命令中的 `.agents`，新会话输入 `$top-paper`。
- **Claude Code** 将 `dest` 改为 `.claude/skills/top-paper`，新会话输入 `/top-paper`。

```sh
src="$PWD/Top-Paper-Skills/skills/top-paper"
dest=".agents/skills/top-paper"

if [ ! -f "$src/SKILL.md" ]; then
  printf 'Check the skill source at %s\n' "$src"
elif [ -e "$dest" ] || [ -L "$dest" ]; then
  printf 'Keeping the existing installation at %s\n' "$dest"
else
  mkdir -p "$(dirname "$dest")" && ln -s "$src" "$dest"
fi
```

命令保留已有安装。系统不便使用符号链接时，也可以将整个 `top-paper` 文件夹复制到对应技能目录，保留原有文件。普通聊天中可直接提供[入口](skills/top-paper/SKILL.md)、所需阶段指南和相关材料。

## 更新

[最新稳定版](https://github.com/Jurio0304/Top-Paper-Skills/releases/latest) · [更新记录](skills/top-paper/CHANGELOG.md) · [升级指南](skills/top-paper/references/updates.md)

**已安装的用户**可以在原来的论文工作区把下面这句话发给助手。旧版用户先升级一次，之后就能在使用时收到提醒。

> 请检查我已安装的 `top-paper`，按 https://github.com/Jurio0304/Top-Paper-Skills 的升级指南更新到最新稳定版。保留本地修改和软链接，遇到冲突先列出差异，升级后告诉我新增了哪些功能。

**订阅 GitHub 通知**。在[仓库首页](https://github.com/Jurio0304/Top-Paper-Skills)选择 **Watch → Custom → Releases**。旧版用户和很少打开技能的用户也能收到发布通知。

**使用时提醒**。从 v1.0.0 起，助手在调用技能时最多每 7 天查询一次 GitHub，每个新版本只提醒一次。检查需要 Python 3、命令执行权限和网络连接，只读取公开版本信息，稿件和工作区内容保留在本地。离线时静默跳过，升级由你主动发起。

设置环境变量 `PAPER_SKILLS_NO_UPDATE_CHECK=1` 可关闭自动检查。在已安装的 `top-paper` 目录运行 `python3 -B scripts/check_update.py --check` 可立即查看版本，保留当前安装。

## 三个常用请求

在 Codex 中用 `$top-paper`，在 Claude Code 中用 `/top-paper`。第 2 个示例使用 Codex 内置的 `imagegen` 绘图。

### 1. 根据研究项目规划论文写作

> $top-paper 请通读我的研究项目，结合代码和实验结果，提炼研究动机、核心思想和主要贡献。给我一份论文大纲和分阶段写作计划，说明先写什么、每节怎么展开、还需要准备哪些实验和图表。

### 2. 一起设计论文的主方法图 Figure 1

> $top-paper 请先读懂我的项目，和我一起定下主方法图要讲什么、怎么画，再画几版完整的 Figure 1，推荐最适合正文的一版。

Codex 会先结合代码、实际配置和实验结果核对论文的核心主张，带着初步方案和你讨论读者第一眼该看到什么、你喜欢怎样的画风，还有哪些疑问需要澄清。

默认会去[顶会论文图库](https://topconf-paper-figure-gallery.cn/)找本领域和其他领域中机制相似的图，对照原论文核实后展示给你。你可以选几张参考图（建议最多 3 张），比如一张参考布局，另一张参考关键操作的画法或配色，也可以一张都不选。

构图明确后，配色未定时可在同一次讨论里比较两三套[多色色卡](skills/top-paper/assets/method-palettes.png)。[配色指南](skills/top-paper/references/method-palettes.md)列出了论文原图和公开色库来源。只换配色时保留原图布局、矩阵和方法细节。讨论沿用你的语言，发给绘图模型的首稿、修图和重试指令全部使用英文。

和你敲定方案、备齐素材后，每个设计子代理才会在独立的上下文中构思自己的画法，撰写绘图提示词，用 `imagegen` 各画一张完整的 Figure 1。默认提供 **3 版完整备选图**，数量可指定。主线程逐版检查科学准确性和视觉效果，推荐一版并说明理由。选定后还可以按需重建为可编辑 PPT。

[主方法图绘制流程](skills/top-paper/references/method-figures.md) · [参考图选择与设计讨论](skills/top-paper/references/method-figure-styles.md) · [可编辑 PPT 示例](examples/learning-with-depth/README.md)

### 3. 调用子代理模拟审稿

> $top-paper 请启动三个独立子代理担任模拟审稿人，分别侧重创新性、技术正确性和实验证据。让他们独立读完论文并给出评审意见，再汇总主要分歧，按优先级列出最值得修改的地方。

[完整中文提示词](skills/top-paper/references/prompts.zh-CN.md) · [模拟审阅实例](examples/forms/05-review.md) · [试用记录与检查题](evals/README.md)

## 可复制的模板

[动机与首图](skills/top-paper/assets/story-sheet.md) · [主方法图中文调用示例](skills/top-paper/assets/figure-prompts.md) · [实验任务单](skills/top-paper/assets/experiment-brief.md) · [证据表](skills/top-paper/assets/evidence-ledger.md) · [写作交接单](skills/top-paper/assets/handoff.md) · [独立审阅任务](skills/top-paper/assets/reader-brief.md) · [投稿交付单](skills/top-paper/assets/delivery.md)

## 和 Rebuttal-Skills 怎样衔接

投稿前用 `$top-paper` 做模拟审稿。收到真实评审后，把投稿快照、原始问题、当届规则和证据表交给 [Rebuttal-Skills](skills/top-paper/references/stages/10-delivery.md) 的 `$rebuttal`。讨论结束后，把实际回复和修稿承诺带回第 10 阶段。两个项目可以独立使用。

## 经验与参考

[六个匿名写作案例](skills/top-paper/references/cases.md)涵盖机制解释、比较条件和术语修改。[虚构论文示例](examples/forms/README.md)演示换对话、追加基线和模拟审稿。写作与绘图指南还参考了 [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)、[ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)、[CCF-A-Skills](https://github.com/kay-kuo/CCF-A-Skills) 等项目。[参考文件与具体借鉴](SOURCES.md)

## Star History

<a href="https://www.star-history.com/#Jurio0304/Top-Paper-Skills&amp;Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Jurio0304/Top-Paper-Skills&amp;type=Date&amp;theme=dark">
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Jurio0304/Top-Paper-Skills&amp;type=Date">
    <img alt="Top-Paper-Skills 的 GitHub Star 增长曲线" src="https://api.star-history.com/svg?repos=Jurio0304/Top-Paper-Skills&amp;type=Date">
  </picture>
</a>
