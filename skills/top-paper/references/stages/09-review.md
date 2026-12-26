# 9. Test what a new reader can recover

Respect the requested depth. A quick read can be one careful pass. For an independent assessment, give each reader a fresh context with only the allowed material. Keep the author's strategy, previous scores, internal evidence ledger and other readers' opinions out of the initial read. Use the [reader brief](../../assets/reader-brief.md).

## Separate the reading from the audit

**Reader pass.** Hand over the version a reviewer would receive, including accessible supplements and instructions. For a first-page test, hand over that page alone. Ask the reader to reconstruct the contribution and locate its strongest support. A reader can reasonably miss a result that exists but is hard to find. Retain that observation even when the author knows the answer.

**Technical audit.** Give a separate auditor the specific claim and the records needed to verify it. Follow the most consequential dependency from paper to implementation or proof. For an online prediction, trace one item through prediction, scoring and state change. For a training-only teacher, identify the input and gradient boundaries and check the inference call. For a headline comparison, inspect the strongest eligible competing row, metric direction and denominator. For a theorem, test assumptions, dimensions, inequality direction and edge cases.

When the user requests several independent reviews, launch distinct agents or chats with isolated histories if available. Assign different questions where useful, such as novelty, statistical design and practical use. Keep each packet self-contained. If isolation is unavailable, deliver a labeled self-review and reusable briefs. Never present role-play as several independent judgments.

## Check the two figures in isolation

For a pre-submission figure review, first show the overview and its caption. Ask what data the method needs at deployment, what receives gradients and where the new idea acts. Next show the result figure and caption. Ask which two conditions are compared, the unit of the difference, which group changes the interpretation and whether the plot can establish the proposed mechanism. Compare those answers with the [story sheet](../../assets/story-sheet.md). A misplaced arrow needs a diagram repair. A missing control needs a scientific decision.

## Decide what to repair

| Reader report | Verify against the record | Action |
|---|---|---|
| “The comparator gets less data.” | Actual loader, split and tuning budget | Correct the comparison, disclose the difference or supply the matched row |
| “The result is missing.” | Can a reader find it beside the claim? | Move the decisive number or add a precise pointer when it exists |
| “This proves the latent factor means X.” | External labels or interventions versus a task-derived proxy | Use an operational description or design a discriminating control |
| “I cannot reproduce the benchmark.” | Released inputs, evaluation path and checkpoint identity | Distinguish replotting, checkpoint evaluation and retraining |

Return a short prioritized list. For each item name the source sentence, reader inference, checked evidence, effect on the claim and exact repair. Separate confirmed errors from plausible objections. Fix validity before visibility, then style. Where the author requests another pass, show only the affected updated excerpt with necessary context and record what changed in the reader's assessment. Stop when the decision is clear. Keep simulations internal and separate from real reviews.

> 请让独立读者只看投稿稿，复述主贡献并定位证据。再用项目记录查最关键的异议，区分“读者找不到”和“确实缺证据”，按对结论的影响排序。
