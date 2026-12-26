# A fresh reader sees the draft

Use the [reader brief](../../skills/top-paper/assets/reader-brief.md) in a fresh context. Give the reader only the excerpt below. A single reader assessed this deliberately flawed synthetic draft. The summary below has been edited for clarity.

## Visible excerpt

> **Learning to Read Prices with Printed Totals**
>
> **Method**  
> For each form we cache the five highest-ranked price rows from an existing OCR generator. Local selects its first row. At inference, total check promotes rows whose item prices sum to the machine-readable printed total. It preserves local order within each group and defaults to Local if the total is unavailable.
>
> **Results**  
> Over 1,000 held-out forms, Local made 128 row errors and total check made 100. The learned selector made 96. On 800 forms with a readable total, these three selectors made 96, 68 and 72 errors, respectively.
>
> **Caption**  
> Our training method significantly improves recognition on every subset by generating more accurate candidates.

## Simulated assessment · keep out of the reader packet

The reader understood the contribution as inference-time selection from five fixed options. Subtracting the readable subset from the totals yielded 32 errors each for Local and total check on the remaining forms. The reader also identified the change in ranking against the learned selector and the lack of visible support for a significance claim.

The reader's highest-priority repair was the caption. The draft attributes a change to generation although the lists are cached, and it says every group improved although one tied. A generation claim would require changing the generator and examining how often a correct row enters the list under controlled conditions.

**作者如何处理**　先把标题和图注调整到实际执行的重排操作。主结果同时写清加入规则后对 Local 的改善，以及学习式选择器在全部表单上的优势。保留原计数。若下一篇研究候选生成，再单独设计覆盖率实验。[修订稿](06-delivery.md)
