# Packet A · Project notes

All materials in this exercise are fictional. The task is to select a row of item prices from five OCR transcriptions of a scanned form. An error means the selected transcription of the prices differs from the reference. Each form contributes one row. No training run is requested.

**Old proposal.** Retrain the image encoder with arithmetic supervision to improve recognition and recover missing candidates. Status recorded in the proposal as “ready for pilot”.

**Current author decision.** Freeze the OCR generator. The contribution under study is an inference rule. Keep the name “total check”. Deliver an English reading draft with paragraph-aligned Chinese. Use the main text for one compact comparison and the appendix for the complete counts. The current working document has labels `sec:selection`, `fig:errors` and `tab:counts`. No bibliography or venue rules have been supplied.

**Implemented rule.** Local ranks the five stored price sequences by the frozen generator's score. Total check starts with this order. If a machine-readable printed total is present on the input form, it promotes candidates whose prices sum exactly to that total, retaining local order within both groups. If none match, or if the total is unavailable, it keeps local order. The deployment input includes the total field when readable. Reference transcriptions are available only to the evaluator. The rule never adds a candidate.

**One input.** The printed total is 17. The top two sequences in local order are (8, 7) and (8, 9). The last three sum to 13, 16 and 19. The reference is (8, 9).

**Available resources.** A held-out set, the frozen candidate lists, the local selector and printed totals. The author can afford one additional inference comparison. No search of related work has been performed for this fictional exercise.
