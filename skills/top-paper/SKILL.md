---
name: top-paper
description: Turn research code, methods and results into a paper. Use for motivation and novelty, experiment design, bilingual drafting, collaborative Figure 1 design, independent method diagrams with imagegen, editable PowerPoint figures, data plots, appendices, editing and pre-submission review. 适用于提炼论文动机和核心思想、与作者讨论主方法图、选参考图、多风格架构图绘制、可编辑 PPT、结果绘图、双语写作和投稿返修。也可检查和升级已安装的 Top-Paper-Skills。
---

# Top Paper

Start with what the author wants to decide or deliver **this turn**. For a local edit, read the passage and its dependencies and return the edit. For a handoff, give the next writer the material needed to work offline. For a paper in progress, recover the current version and resume at the first unresolved decision. Use the author's language for discussion and the requested manuscript language for copy.

## Skill updates

For an explicit version check or upgrade of `top-paper`, follow the [update guide](references/updates.md). A check alone never installs anything.

On ordinary use, the lead assistant runs `python3 -B scripts/check_update.py` from this skill's directory when local execution, network access and a separate note are allowed. Skip this check in subagents, offline sessions and output-only tasks. The script handles the seven-day interval. If it reports an update, add one line outside the author's text with both versions, the release link and an invitation to reply “Update top-paper” in the user's language. Skip failures silently and continue the task without requesting extra access for reminders.

## When the author brings a working project

Recover the current implementation and strongest comparable result. Trace one example through the nearest approach and this method. Use the [motivation guide](references/motivation.md) to identify the constraint, the changed decision and a competing explanation. Translate the chosen insight into the introduction, first figure and decisive experimental question. If results are pending, write the supported scientific content and keep predictions distinct from measured outcomes.

For a **new main method figure**, follow the [Figure 1 workflow](references/method-figures.md). **Discuss the design with the author before writing any image prompt or generating images.** The lead traces the research idea, offers meaningful choices, asks open questions and brings [inspected paper figures](references/method-figure-styles.md) for selection. Recommend up to three references. Wait for the author's decisions and resolve missing materials. Then give each independent designer a fresh context and one complete Figure 1 to draw with `imagegen` (three alternatives by default). The lead reviews the images and recommends one.

Use **English only** for every method-figure prompt, including edits, retries and prompts delivered without rendering. Discuss the figure in the author's language.

Respect requests for planning, critique, a prompt alone, a local edit or an editable PowerPoint. Keep measurements in the [data plotting workflow](references/result-figures.md).

## Choose the working stage

Read only the guides needed for the request. The numbers describe a useful order for a new paper. Each guide also works on its own.

| Starting point | Guide | Deliverable |
|---|---|---|
| Prior work, a puzzle or competing ideas | [1 · Question](references/stages/01-question.md) | Nearest comparison, testable difference and reason to proceed or pivot |
| A mechanism, a deadline or a compute budget | [2 · Experiments](references/stages/02-experiments.md) | Shared controls, success and failure interpretations, work assignments |
| Code, tables, logs or conflicting claims | [3 · Evidence](references/stages/03-evidence.md) | Traceable comparisons, admissible wording and unresolved discrepancies |
| A new chat, another model or a coauthor | [4 · Handoff](references/stages/04-handoff.md) | Self-contained facts, fixed decisions, next prompt and return format |
| A working method, results or a changing thesis | [5 · Story and layout](references/stages/05-story.md) | Research motivation, central insight, first figure and paper layout |
| A section, a blank page or a bilingual draft | [6 · Draft](references/stages/06-draft.md) | Manuscript prose in the requested format, with author questions kept separate |
| A method figure, plot, supplement or derivation | [7 · Figures and appendix](references/stages/07-figures-appendix.md) | Method figure variants, data plot, panel-to-table map, appendix or proof |
| A passage, page limit, new baseline or TeX merge | [8 · Edit](references/stages/08-edit.md) | Scoped revision with affected numbers, terms and cross-references reconciled |
| A skeptical read before submission | [9 · Independent review](references/stages/09-review.md) | Reader-visible blockers, evidence checks and prioritized repairs |
| A submission, journal revision, final copy or reuse | [10 · Delivery](references/stages/10-delivery.md) | Version-specific package, commitment check or adaptation for a new audience |

For a multi-turn collaboration, see the [copyable Chinese prompts](references/prompts.zh-CN.md). For a difficult interpretation or terminology choice, consult the relevant [anonymized writing case](references/cases.md). Follow the author's chosen checkpoints. When they request the full job and sources suffice, carry it through. A plan, a simulated review and a writing request each have their own scope. Keep new runs, code changes, external transfers and posting within explicit authorization.

## Work from the right record

- For **what readers saw**, use the submitted version. For **what ran**, follow the active entry point, resolved config and corresponding run. For **what was measured**, cite the result artifact and row, metric, split, comparator and uncertainty unit. For **what to edit**, follow the author's designated source. Flag consequential conflicts at the affected claim and continue independent work.
- Link each substantial claim to a measurement, derivation or verified source. Keep hypotheses, planned studies, reported values, independently checked values and interpretations distinct. Preserve contradictory outcomes. Never fill gaps with invented results, citations, guarantees or simulated feedback.
- Keep the headline as strong as the comparison permits. Anchor a mechanism claim to the comparison that varies that mechanism. Attribute a complete system's result to the complete system. Put the condition that changes the conclusion next to the result.
- Return clean copy separately from internal notes. For a continuing project, preserve approved wording, open items and the next task in the [handoff sheet](assets/handoff.md) or inline. Use existing project records when they already serve this purpose. Avoid creating paperwork for a one-line request.

When real reviews arrive, preserve the submitted snapshot, original questions, current rules and supporting evidence for the author-response workflow. If available, **Rebuttal-Skills** handles the exchange. Bring the actual commitments back to stage 10. This skill runs independently of that companion.
