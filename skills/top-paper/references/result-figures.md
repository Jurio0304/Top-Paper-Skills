# Result figures · choose the comparison, then the visual form

Start with a sentence the figure should let a reader verify. Identify the contrast, independent unit and denominator. Choose between a figure and a table. If the reader needs exact values for many unrelated metrics, lead with a table. Use a plot when the shape, pairing, trend or exception carries the argument.

## Curate the existing analyses

Inventory candidate plots by question, input version, coverage, reliability and space at the intended width. Put the decisive comparison and the exception that changes its reading in the main paper. Use the appendix for full grids and repeated diagnostics. Assign each panel one sentence. If two panels make the same point, keep the one that presents the relevant denominator or control more clearly.

When selecting an especially informative example, record the rule. A best case picked after seeing the outcomes illustrates a possibility. Show the complete range and the frequency of the pattern separately. Preserve evaluated failures. Keep original coordinates for repeated projections and identify separately fitted spaces.

## Match the chart to the decision

| Question | Good first design | Guardrail |
|---|---|---|
| Which method has the better aggregate score? | Aligned dots with direct values, or a compact table | Label the displayed range. Start magnitude bars at zero. |
| Is the gain widespread or driven by a few units? | Paired scatter with equality line or per-unit differences around zero | Join units by stable ID. Marginal averages cannot recover pairings. |
| Does performance change with a budget or time? | Common-axis curves with distinct markers, or aligned small multiples | Plot measured settings. Label gaps, irregular spacing and uncertainty units. |
| Is an effect concentrated in a subgroup? | Overall endpoint beside group contrasts using the same comparator | Show group sizes and aggregation. A descriptive difference alone does not establish an interaction. |
| Which stage improves a full system? | Ordered component comparison under matched conditions | A different training budget or decoding policy needs its own comparison. |
| Which cases still fail? | Matched inputs in rows, methods in columns, fixed crop and scale | Disclose selection, exclusions and normalization. Keep original evidence intact. |

## Plot from records

Use actual data or explicitly synthetic teaching inputs. Bind every panel to a file, row filter, metric function, unit, uncertainty definition and ordering. When a figure must be redrawn from supplied numbers, preserve precision and mark any transcription limits. If data are missing, deliver a layout and missing fields. Never infer a missing curve from aesthetics.

For pooled accuracy, divide the sum of correct counts by the sum of eligible counts. For a macro-average give every specified unit equal weight. Distinguish percentage points from relative percent. For paired uncertainty use the independent units available to the analysis. Draw no confidence band from a single aggregate. Across-run variation and uncertainty for a fixed model answer different questions.

## Design for the printed page

- Reuse the method figure's visual vocabulary. Give the focal method one accent, keep reference systems distinct through shape or line pattern and make grayscale distinctions recoverable.
- Align panel baselines and type sizes. Share one legend when labels repeat, or label the series directly. For dense panels, remove duplicate labels before shrinking text. Keep the same scale where the reader compares magnitudes across panels. Make deliberate scale changes obvious.
- If choosing between error bars and a band, keep the data, axes and size fixed. Use bars for sparse measured settings. A band implies continuity, so justify the interpolation or break it at gaps.
- Place the figure and caption in the real template when available. If it crowds the page, move a secondary panel to its linked destination or change the layout. Preserve legibility.

Supply the requested artifacts. For a reproducible plotting job, include the plotting source or editable chart, data slice or permitted recipe, vector PDF or SVG, preview and caption. Keep calculations in the data pipeline. Use the [evidence ledger](../assets/evidence-ledger.md) for a panel-to-table index. Report unavailable files, font or render limits separately.

> 给每个候选面板写出一句能从图里读出的结论。按真实栏宽选择主图和附图，用同一份数据导出矢量图和预览。图注明确比较条件、样本数和误差定义。
