# Before the stronger baseline arrives

## 1 · What is worth testing?

The question is whether matching a printed total helps select the correct row among the same five options. The retraining idea is an old proposal. For the example in A, Local chooses (8, 7), which sums to 15. Total check promotes (8, 9), which sums to 17. This shows how the rule operates. Aggregate performance needs the held-out evaluation.

**One additional comparison.** On readable forms, keep the five candidates, local scores and scored IDs fixed. Apply the same rule with printed totals randomly reassigned between forms under a predeclared permutation. Preserve the multiset of totals, log chance matches and keep unreadable forms unchanged. Compare errors for true totals and reassigned totals against Local. A difference would support the value of form-specific information under this control. A tie would leave the explanation open. One permutation gives a diagnostic. A claim about performance across random permutations would require further evidence.

This test is **planned**. Novelty against prior literature is also open.

## 2 · Portable handoff to a fresh writer

> **本轮交付**　只写英文结果段和图注，再给逐段对应中文。图标识为 `fig:errors`，附表为 `tab:counts`。作者已确认名称 Local 和 total check。保留推理路径，旧训练提案已停用。
>
> **可直接使用的事实**　每张表单评一行，价格序列与参考行有任何差异都算错。两个选择器使用同一批预先留出的表单和每张表单相同的五个固定 OCR 候选。Local 取模型首选。total check 将价格之和等于可读印刷总额的候选前移，组内顺序保持不变。无匹配或总额不可用时沿用原顺序。参考行只用于评测。
>
> **按图中顺序**　B1 总额可读，800 张中 750 张候选含参考行，Local 错 96，total check 错 68。B2 总额不可用，200 张中 182 张含参考行，二者均错 32。合计 1,000 张，932 张含参考行。错误率按总错误数除以总表单数，分别为 12.8% 和 10.0%。
>
> **限制**　汇总后净少 28 个错误，无法逐张区分纠正和新增错误。候选覆盖率固定为 93.2%。没有逐张配对记录、显著性检验、可核对的原图或打乱总额的结果。
>
> **下一轮提示**　请用上面材料给出干净正文和可独立阅读的图注。表注回指主图。作者核对事项单列。

## 3 · Reading draft from that packet

**Results.** Adding total check to Local reduced row error from 12.8% to 10.0% across 1,000 held-out forms. On the 800 forms with readable totals, error fell from 12.0% to 8.5%. On the remaining 200 forms, the rule retained the local ranking and both selectors had 16.0% error.

**Figure caption.** Row error for two selectors on identical five-candidate lists. Groups show forms with readable totals, forms without a usable total and the pooled set. A row counts as an error if any item price differs from the reference. Lower is better. The pooled rate divides all errors by all forms. The appendix reports the counts in `tab:counts`.

**结果。** 在 1,000 张留出表单上，向 Local 加入 total check 后，行错误率从 12.8% 降至 10.0%。在总额可读的 800 张表单上，错误率从 12.0% 降至 8.5%。在其余 200 张表单上，该规则沿用原排序，两种选择器的错误率均为 16.0%。

**图注。** 两种选择器在相同的五候选列表上的行错误率。依次展示总额可读组、总额不可用组和合并结果。任一商品价格与参考行不符即计为行错误。错误率越低越好，合并错误率为总错误数除以总表单数。完整计数见附录 `tab:counts`。

**Author check.** The supplied counts support the caption text. Visual placement and legend mapping require the actual figure.
