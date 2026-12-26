# 5. Decide what the reader should remember

Begin with the strongest defensible sentence. Ask what the closest credible alternative already accomplishes and which remaining failure the reader can observe. If the story needs an untested interpretation, write the strongest measured finding first and place the interpretation beside the evidence it still needs.

If the starting point is a codebase or a list of modules, work through [motivation from implementation](../motivation.md). A useful output for a new paper is the [first-page working sheet](../../assets/story-sheet.md). For an existing draft preserve the author's thesis when the evidence supports it.

## Recover the argument in four sentences

1. Describe the consequential setting, the available information and the decision that matters.
2. Credit the closest approach. Name the specific information it loses or assumption that fails, and the resulting observable error.
3. State the insight and the single operation that makes it testable. Use a compact example when the difference is hard to see in a diagram.
4. Name the decisive comparison, its setting and the implication supported by the result. In a proposal, give a prediction and a result that would change the plan.

For a measurement paper, substitute a question, missing measurement, discriminating design and finding. For a theorem, use assumptions, obstruction, construction and guarantee. Check each adjective in the working title against these sentences. Save naming decisions until the contribution is clear.

**Example.** The lab can record a second sensor that a deployed device cannot carry. A two-input predictor would require that sensor at test time. The project uses the second view to supervise training while keeping the deployed prediction path unchanged. The decisive experiment tests whether matching views of the same example improves performance beyond extra class-level supervision.

## Give each contribution a test and a location

| Reader question | Decisive material | Main text | Linked detail |
|---|---|---|---|
| Which information changed? | One traced example and the inference rule | Method diagram and equation | Implementation, assumptions and failure cases |
| Did it help? | Matched comparator under the primary metric | Main table with an informative exception | Complete protocol and per-condition rows |
| Why this mechanism? | Strongest alternative explanation and the control that separates it | Decisive ablation or diagnostic | Full matrix and sensitivity |
| Where could it be used? | Actual end metric, cost and evaluated population | Bounded implication | Environment, exclusions and limits |

Select rows that fit the project. A contribution list should have distinct scientific jobs. A shared training schedule may deserve an implementation paragraph. A stronger baseline that changes the headline belongs near the headline.

## Plan the first page as one argument

A title tells the reader what changed. The opening makes the cost of the old assumption concrete. A figure shows where the proposed change occurs. Its caption identifies the critical connection and the first experiment checks it. Let each part teach something new while retaining the same terminology. Give the title, abstract and figure to a fresh reader if the central idea is hard to recover.

## Allocate space

Use the target format and known page rules. Sketch page or column allocations for the argument, figures, captions and mandatory items. Put definitions required to judge fairness where the first comparison appears. Move full grids, secondary breakdowns and long derivations to named destinations. Preserve a pointer in both directions. If the budget is unknown, propose relative priorities and mark page fit as open.

For a thesis or multi-paper synthesis, find an observable shared across studies. For each chapter record what it establishes, which question it leaves and what the next study can test. Distinguish existing results, proposed bridges and studies on different populations. A joint claim needs a joint test.

> 请把现有主张压成四句话，指出每项贡献最有力的对照和例外。给出正文和附录各自的图表安排，标清哪些证据必须紧跟主张。
