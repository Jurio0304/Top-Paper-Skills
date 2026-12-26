# 3. Turn implementation and results into defensible claims

Use the [evidence ledger](../../assets/evidence-ledger.md) to connect each proposed sentence to the actual computation and an identifiable result. When the author supplies only a table or a collaborator's report, preserve that attribution and identify which underlying artifacts remain unchecked.

## Trace the active implementation

Follow the experiment entry point through the resolved configuration, model selection, forward pass, loss and evaluation script. Record the revision, checkpoint and result location. Map historical names to manuscript terms. A configuration field can exist without affecting the active computation. Check where the value enters the operation, especially for a claimed intervention. If an analysis imports a different implementation, state which figures or tables it affects.

Track information access separately during training, hyperparameter search, checkpoint selection, online updates and final scoring. A model may update without target labels while its hyperparameters were chosen using target scores. In that case, describe the update rule as label-free and the evaluation as target-tuned. Reserve independent generalization claims for genuinely untouched evaluations.

## Reconstruct the comparison

1. Locate the underlying rows or predictions. Recover the cohort, split, exclusions, metric direction, units, denominator and aggregation order. Preserve the distinction between a pooled error rate and the mean of group rates.
2. Identify the strongest comparable baseline across the main text and supplement. Separate protocol changes, auxiliary inputs, tuning budgets and downstream postprocessing. Keep losing conditions visible. Record which results came from an official implementation, a reproduction or a local adaptation.
3. Check what varies across observations. Match paired results by the independent unit and split. Overlapping windows from one trial share observations. Treating them as independent can overstate precision. Report what an interval or standard deviation measures. Aggregate means alone cannot recover the paired differences.
4. If sources disagree, isolate the disputed cell, preserve both sources and continue with uncontested findings. Keep exploratory runs, interrupted jobs and planned analyses distinct from final results.

For a published result, distinguish a mean across training runs, the score of the weight file selected for release, and a new evaluation of that file. For a held-out benchmark, keep the official result separate from a local proxy. Multiple candidates decoded from the same weights share one trained model.

## Worked example with invented values

On the same held-out items, raw error rises from 12.0% to 12.6%. After a shared reranker, error falls from 8.0% to 7.2%. Both systems used the same candidate budget. Only aggregate scores survive.

**Supported wording**  
“With reranking, the proposed system reduced observed error by 0.8 percentage points. Before reranking, its error was 0.6 points higher.”

**Still open**  
The comparison leaves the mechanism of the gain unresolved. A claim of improved raw prediction contradicts the observations. A paired significance claim requires the missing paired evidence.

Return each claim with its source, supported wording, strongest contrary evidence, unresolved question and affected manuscript locations.

> 追到实际执行的代码与结果行。按主张列出最强反例、可直接写进论文的英文句子，以及还缺哪项证据。
