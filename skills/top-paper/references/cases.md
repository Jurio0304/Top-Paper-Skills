# Six writing decisions from research projects

These are anonymized composites. The English sentences are newly written examples. Reuse their reasoning when the evidence matches. Replace the scientific content with the actual record. The [Chinese prompts](prompts.zh-CN.md) cover the corresponding collaboration steps.

## 1 · Does the method improve the candidates or the choice?

**Signal.** The first choice improves while the correct answer appears in exactly the same candidate pool. A proposal for a different method remains in the directory.

**Decision.** Confirm the deployed operation in the current run. Measure the correct answer's presence anywhere in the list separately from the selected answer's correctness. Check the downstream system and the raw predictor separately. If candidate generation also changed, isolate the two interventions before assigning credit.

> With the candidate list held fixed, the revised score selected the correct sequence more often. The remaining failures include cases in which none of the candidates matched the reference.

**写作要点**　给“能否选对”和“有没有正确候选”各留一个指标。旧提案可解释研究动机，终稿方法以当前运行记录为准。

## 2 · What does a learned quantity mean?

**Signal.** Two scores respond differently to controlled corruption and contextual ambiguity. No independent reference identifies the underlying causes.

**Decision.** Name the behavior measured by each test. Derive the actual claim from controlled changes, comparisons on matched examples and negative controls. A stronger claim about a latent cause needs independent evidence that distinguishes competing mechanisms.

> The first score increased under added noise. The second varied across contexts for the same target. We use these responses as operational indicators of reliability and ambiguity.

**写作要点**　把“响应模式不同”写成可核验的发现。额外解释若需要独立测量，就交代下一步怎么区分。

## 3 · Where did the extra information enter?

**Signal.** The training graph draws two branches. The paper reports a standalone predictor and an ensemble with a downstream decoder. The headline number belongs to the ensemble.

**Decision.** Draw training and inference paths separately. Mark detached targets, shared parameters and any teacher that disappears at inference. Compare like-for-like predictors for the component claim. Name the extra processing wherever the ensemble result appears. If an early stop predates the intervention, exclude that run from the intervention analysis with a reason.

> The auxiliary view supplies targets during training. At inference the predictor takes only the primary input. We report its standalone error separately from the error after decoding and fusion.

**写作要点**　训练阶段可以依靠额外信息。推理输入、部署系统组成和模块归因各有一条证据路径。

## 4 · What does “online” allow?

**Signal.** The update never reads a reference label, yet the team used target scores to choose hyperparameters. Another table uses the entire sequence to fit normalization before scoring it.

**Decision.** Draw training, selection, calibration, prediction, update and scoring on a timeline. Record the first scored index. Separate whole-sequence adaptation from prefix-only or predict-then-update evaluation. Check timestamps before calling the procedure causal.

> Each prediction used the state available before the current update. Updates used unlabeled observations. We selected the configuration using target-set scores, so this comparison is exploratory.

**写作要点**　“更新时无标签”和“目标集完全留出”需要分别核实。比较评分样本时写明校准前缀是否计入。

## 5 · What changes when the appendix joins the main table?

**Signal.** A new comparator wins one endpoint. Some historical cells retain means alone. Another model uses additional inputs.

**Decision.** Establish eligibility row by row, preserve the stronger competitor and group methods with additional information explicitly. Revisit the headline delta, rankings, highlights and significance marks. Preserve the comparison that isolates a design change even if a different system now leads.

> Adding the consistency rule improved the fixed ranker. The learned system achieved the lowest overall error, with its largest advantage on incomplete inputs.

**写作要点**　固定基线回答组件是否有用，最强可比系统回答实际表现。原始配对记录缺失时，保留可复核的描述统计。

## 6 · Which uses of the same term should change?

**Signal.** One word is doing three jobs in the article. It describes the output representation, the operator that constructs it and a separate preprocessing step applied to targets.

**Decision.** Build a small object–operation map, then check the title, keywords, figure labels, ablation names, supplementary title and submission fields. Preserve the distinction in the clean manuscript, marked copy and response.

> The encoder produces a discrete representation through vector quantization. We evaluate the effect of quantizing the training targets in a separate ablation.

**写作要点**　先识别词语指向的科学对象，再改文字。图内变量、表头和投稿系统元数据都可能沿用旧名。
