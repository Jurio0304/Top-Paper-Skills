# After the stronger baseline arrives

## What changed?

Adding the rule to Local still removes 28 errors on net. The learned selector is now the best system overall. It makes four more errors than total check on readable forms and eight fewer on the remaining forms. Preserve both comparisons and name the question each answers.

### English copy

**Title**  
Using Printed Totals to Rerank OCR Transcriptions of Item Prices

**Abstract excerpt**  
On 1,000 held-out forms, adding total check to Local reduced pooled row error from 12.8% to 10.0%, with all of the gain on forms with readable totals. A learned selector achieved 9.6% overall.

**Main comparison**  
With readable totals, total check had the lowest observed row error at 8.5%, compared with 9.0% for the learned selector and 12.0% for Local. When the total was unavailable, total check retained the local ranking. Both then had 16.0% error, compared with 12.0% for the learned selector.

**Caption for `fig:errors`**  
Row error for Local, total check and the learned selector on the same five OCR candidates per form. The groups show readable totals, unavailable totals and the pooled set. A row is incorrect if the selected price sequence differs from the reference. Lower is better. Pooled error divides the total number of incorrect rows by the number of forms. Appendix Table `tab:counts` reports the underlying counts.

**Conclusion**  
The printed total helped select among existing candidates when it was readable. The learned selector made four fewer errors overall.

### 中文核对稿

**标题**　利用印刷总额对商品价格行的 OCR 转写候选重新排序

**摘要节选**　在 1,000 张留出表单上，向 Local 加入 total check 后，合并行错误率从 12.8% 降至 10.0%，收益全部来自总额可读的表单。学习式选择器的合并错误率为 9.6%。

**主比较**　总额可读时，total check 的行错误率最低，为 8.5%，学习式选择器和 Local 分别为 9.0% 和 12.0%。总额不可用时，total check 沿用 Local 的排序，两者错误率均为 16.0%，学习式选择器为 12.0%。

**图注**　Local、total check 和学习式选择器在每张表单相同的五个 OCR 候选上的行错误率。分组依次为总额可读、总额不可用和合并结果。所选价格序列与参考行不同即计错。错误率越低越好。合并错误率为错误行总数除以表单总数。完整计数见附表 `tab:counts`。

**结论**　印刷总额可读时，这一信息有助于从已有候选中选出正确行。学习式选择器在全部表单上少错四行。

### Appendix Table · `tab:counts`

Counts underlying `fig:errors`. The reference can be present anywhere in the five candidates. Error columns count incorrect first choices. Each form contributes exactly one row.

| Total | Forms | Reference in list | Local errors | Total check errors | Learned errors |
|---|---:|---:|---:|---:|---:|
| Readable | 800 | 750 | 96 | 68 | 72 |
| Unavailable | 200 | 182 | 32 | 32 | 24 |
| Pooled | 1,000 | 932 | 128 | 100 | 96 |

## Internal delivery note

- **B1 + B2** support the fixed-ranker comparison. The change is 2.8 percentage points. All methods share 93.2% candidate coverage. A correct selection is impossible on the other 68 forms.
- **C1 + C2** support a system comparison. The learned selector differs in training and design. Its 0.4-point overall advantage over total check cannot identify a component effect.
- Preserve `sec:selection`. Synchronize the new series in the figure, caption, appendix, abstract and conclusion. Keep the two selectors' identical results on the unavailable group visible.
- The aggregate export supports descriptive rates. A paired significance test, the planned shuffled-total result, visual inspection and current venue checks remain open. This is a reading draft. No upload took place.
