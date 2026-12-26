# 6. Draft the paper from the evidence

Start from the agreed four-sentence argument, terminology, figure plan and evidence for the requested section. Reuse accepted passages. If a new result changes the central claim, flag that change and identify the affected sentences. For a single-section request, deliver that section directly.

## Write the technical core first

1. **Method.** Define the task and what information is available at each step. Walk through one example from input to prediction. Introduce each symbol where its operation first matters, then connect the objectives to that path. For an online method, say which parameters produced the current prediction, when the update occurs and who sees the reference label. Keep training schedules with implementation details unless the schedule itself defines the intervention.
2. **Setup and main results.** Establish the split, comparison unit, metric direction and system configuration before interpreting the main table. Open each results paragraph with the finding that answers its question. Give the relevant comparison and magnitude, then explain its scope. Separate a matched module comparison from the performance of a complete system with additional processing.
3. **Ablations and analysis.** Connect a changed component to a competing explanation. If reordering a fixed candidate set improves the first choice while full-set coverage stays constant, report better ranking within that set. A claim about generating better candidates needs a separate comparison. Give mixed findings a place where they qualify the interpretation.
4. **Introduction and related work.** Work back from the decisive evidence to the problem, nearest alternative, remaining gap and technical insight. For each contribution, identify the result or argument that earns it. Organize related work by the distinction a reader needs to understand the design.
5. **Title, abstract and conclusion.** Choose a title that names the task and the distinctive operation or finding. Trace any acronym to the author's approved name. Test words such as “robust” against the evaluated shifts. In the abstract, keep the condition attached to the headline result. Use the conclusion to explain what the result enables and where evidence ends.

## Learn from a paper without importing its claims

When the author supplies an exemplar, read the relevant passage in context. Write a short margin note for each move. What did the reader know at entry? What operation or observation changes their understanding? What question now motivates the next paragraph? Rebuild those relationships from the current project's evidence. Leave the exemplar's wording, claims, citations, numerical values and paragraph count with the original.

For example, a paper may first show an ordinary case, change one condition and explain why a standard assumption then fails. In a new paper, select a grounded pair of cases that exposes its own assumption. A visually similar example without that contrast serves little purpose.

## When the last experiment is still running

Draft the supported parts now. Explain why the comparison matters, what is fixed and which outcomes distinguish the explanations. Keep competing interpretations in the author notes. When the values arrive, resolve the interpretation and propagate the observed result to the abstract, contribution statement, figure, table and conclusion. Fit the final text to the venue budget after the scientific dependencies are clear.

## Deliver in the agreed format

For bilingual review, give the complete English section first, followed by paragraph-aligned Chinese. Keep symbols, quantities, comparisons, uncertainty and citation markers aligned. Translate the strength of the claim too. “Consistent with” can become “与……一致”. Preserve that distinction from “证实”.

In a reading draft, keep stable markers such as [R1] beside the supported sentence. List new markers with verified original titles and reuse existing IDs. For English LaTeX, use the manuscript's macros, labels and verified bibliography keys. Keep missing sources and questions outside the manuscript. In staged collaboration, record the accepted version and next requested section.

> 沿用已确认的四句主线和图表安排，本轮只写方法。先给完整英文，再按段给出中文核对稿，新增文献沿用已有编号顺序。
