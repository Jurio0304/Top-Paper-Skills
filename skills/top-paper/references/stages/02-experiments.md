# 2. Design experiments that distinguish explanations

Start with the sentence the author wants to write. Give it an ID and name a plausible explanation that would make this sentence misleading. Design the comparison around the difference between the explanations. Use the [experiment brief](../../assets/experiment-brief.md) when another person or agent will execute the plan.

## Choose a discriminating comparison

Suppose a longer history improves prediction. The extra branch also increases capacity. Compare the long-history model against a short-history model with the same capacity and training budget. Include a strong simple predictor. Freeze the prediction time and the information accessible at that time. If a shuffled history is informative as a control, specify which structure the shuffle preserves and what it destroys.

Before seeing the result, state how each outcome changes the paper. Beating the original baseline alone supports a system comparison. A gain over the matched short-history model supports the value of the extra history under that protocol. Losing to the simple predictor limits the practical recommendation. An interval spanning meaningful gains and losses leaves the effect unresolved.

## Reuse what can answer the question

| Available evidence | Next action |
|---|---|
| Matching saved predictions and reference IDs | Align examples, recompute the metric or estimate paired uncertainty. |
| Compatible frozen checkpoints and a new evaluation condition | Run inference with the registered selection rule and preserve per-example outputs. |
| A change to training supervision, initialization or the learned intervention | Train only the missing conditions after checking existing runs for exact matches. |
| Missing split identity or unclear checkpoint selection | Recover the provenance or mark the comparison exploratory. |

Record the split, exposure to labels, tuning budget, actual optimizer updates, seed roles, evaluation unit and stopping rule. Distinguish a branch that trained without benefit from a run that stopped before the branch activated.

## Turn the comparison into a paper decision

Write the intended panel caption as a question before assigning work. Map each arm to the specific inference it permits. A shared comparator is valuable when its data, training, scoring and selection conditions match every use. If the main comparator and a diagnostic answer different questions, retain both labels when merging the results.

For a tight budget, prefer a comparison whose opposite outcomes would lead to different paper claims. A negative result may justify a narrower contribution or a different explanation. Do not keep rerunning a completed protocol to rescue the preferred story.

## Hand off the work

Give each task one owner, required inputs, fixed settings, allowed change, output location, deadline and acceptance condition. Identify dependencies and a fallback if the work remains incomplete. A planning request ends with the brief.

> Reuse the frozen split and parent checkpoint. Vary only the history supplied to the second branch. Save aligned predictions, run configuration and stopping step. Flag any input mismatch before combining results.

When execution is authorized, launch independent jobs in parallel within the agreed budget. Prefer idle GPUs and share when memory permits. Use a persistent session or `setsid`, separate output directories and a record of the code revision, parent checkpoint, command, process ID and device. A failed prerequisite blocks its dependents. Return active jobs, remaining dependencies, status and recovery commands, and where to collect results. Keep running jobs separate from completed evidence.

> 先列竞争解释和能区分它们的对照。把已有预测可回答的问题、需重新推理的项目和必须重训的条件分开，写成可直接交接的任务。
