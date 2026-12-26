---
name: top-paper
description: Turn research code, methods and results into a paper. Use for motivation and novelty, experiment design, bilingual drafting, method diagram prompts, editable PowerPoint figures, data plots, appendices, editing and pre-submission review. 适用于从项目提炼论文动机和核心思想、科研绘图与可编辑 PPT、双语写作和投稿返修。
---

# Top Paper

Start with what the author wants to decide or deliver **this turn**. For a local edit, read the passage and its dependencies and return the edit. For a handoff, give the next writer the material needed to work offline. For a paper in progress, recover the current version and resume at the first unresolved decision. Use the author's language for discussion and the requested manuscript language for copy.

## When the author brings a working project

Recover the current implementation and strongest comparable result. Trace one example through the nearest approach and this method. Use the [motivation guide](references/motivation.md) to identify the constraint, the changed decision and a competing explanation. Translate the chosen insight into the introduction, first figure and decisive experimental question. If results are pending, write the supported scientific content and keep predictions distinct from measured outcomes.

For a method diagram, follow the [method figure workflow](references/method-figures.md). Return [copyable prompts](assets/figure-prompts.md) when the author wants to generate a reference in ChatGPT. When they supply a reference for an editable PowerPoint, reconstruct native objects and verify the paths. For a quantitative figure, [plot directly from the data](references/result-figures.md). The same visual vocabulary can connect both kinds of figure.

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
| A plot, supplement or derivation | [7 · Figures and appendix](references/stages/07-figures-appendix.md) | Diagram, data plot, panel-to-table map, appendix or proof |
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
