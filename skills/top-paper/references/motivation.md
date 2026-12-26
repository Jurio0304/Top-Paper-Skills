# From a working system to a research idea

Use this when the project exists and the introduction still reads like a changelog. The author may already know the idea. Preserve it when the evidence fits. For a new thesis, deliver the best supported reading and the strongest rival that would change the paper.

Match the author's requested scope. For a one-sentence motivation, return the sentence. The first-page exercise below is optional for a larger drafting request. A prompt-only request ends with the prompt.

## 1. Reconstruct one consequential decision

Read the actual task, the closest prior approach, the working method and a decisive comparison. Choose a case that exposes the difference. A failure case, a tie under easier conditions or a surprising metric reversal can be more informative than the largest win. Mark any invented toy example as illustrative.

Walk the same input through both approaches. Track **what is available, what is discarded, when a choice becomes irreversible and what later decision depends on it**. If the two paths differ in compute, tuning, data or inference inputs, expose that difference before attributing the gain. A low baseline score alone cannot identify a failure mechanism.

## 2. Explain the tension without module names

Set aside acronyms, performance numbers and implementation names for a moment. Ask what two goals or constraints are in tension. Name the assumption the previous design makes and show where it matters. Move up one level of abstraction, then back down to an operation and a test.

| Observation in a project | Possible research question | A comparison that can change the explanation |
|---|---|---|
| One prediction is reused as the next training label | Must the system commit to one answer to learn from ambiguous feedback? | Fix the candidate set and update budget. Vary how supervision uses the candidates. |
| A second sensor is present only during training | Can information unavailable in deployment teach the deployed predictor? | Keep teacher outputs and the loss fixed. Break only example-level pairing within class. |
| A correction improves the average but hurts some sessions | When should a model trust a correction over its original prediction? | Compare learned admission with an equally tuned fixed mixture on the same predictions. |
| A faster system changes the batching policy | Which workload property makes the speedup possible? | Hold requests and latency target fixed. Vary batch composition and include short jobs. |

Two checks prevent empty abstraction. If the insight would describe almost any paper after swapping the task name, restore the specific constraint. If the reader still needs an acronym to understand the problem, explain the decision the component makes.

## 3. Choose the story the evidence can sustain

When alternatives are credible, compare them on the same criteria. Which names a real problem? Which survives comparison to the closest work? Which explains an observation the rival would miss? What new evidence would each require? Use the [story sheet](../assets/story-sheet.md) for a substantive choice.

For a training-only sensor, distinguish three nested statements.

- **Feasibility.** The deployment graph runs on RGB alone. Inspect the inference call, preprocessing and checkpoint selection.
- **Performance.** Additional supervision improves observed RGB accuracy. Compare to an equally trained RGB baseline.
- **Interpretation.** Matching a teacher to the particular example has value beyond class-level supervision. Compare paired targets against a within-class permutation with the same inputs, target distribution and optimization budget.

A win against the first baseline alone leaves the interpretation open. If the shuffled condition ties the paired one, lead with the supported performance result and keep the more specific explanation as a question. If neither improves, preserve the negative finding and revisit the proposed benefit. Never report a post-hoc motivation as a prediction registered before the study.

## 4. Make the insight visible before writing the whole paper

For a full story plan, write a sentence for a colleague outside the immediate subfield. Then produce a short introduction opening, a one-line brief for Figure 1 and the first experimental question. The three should give the reader complementary information.

**Illustration**

> A lab can record synchronized color and depth images, while a deployed camera may capture only color. This discrepancy makes depth valuable as a potential teaching signal even when the final classifier must run on RGB alone. We train an RGB classifier against soft predictions from a frozen depth model and ask whether the alignment of the two views matters.

**First figure.** Show where depth enters the training objective. Repeat the exact student below in its deployment path.

**First experiment.** Does the trained RGB classifier outperform the same classifier trained with labels alone? Then isolate the importance of pairing.

**Reader check.** Give the title, abstract, first figure and caption to a reader without the project notes. Ask them to name the constraint, the changed decision, the evidence and what must be present at test time. If the reader thinks depth is required at inference, repair the arrow or sentence that created the inference. If the evidence is genuinely missing, return to [experiment design](stages/02-experiments.md).
