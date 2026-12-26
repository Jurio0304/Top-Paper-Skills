# Learning with depth, deploying with RGB

[方法图 PPTX](method.pptx) · [方法图 PDF](method.pdf) · [数据 CSV](results.csv) · [结果图 SVG](results.svg) · [结果图 PDF](results.pdf)

**This is a fictional teaching project.** The task, model behavior and counts are synthetic. Figure 1 was built directly with editable PowerPoint objects. Figure 2 uses the counts in [results.csv](results.csv). No experiment or image generation was run for this example.

## What belongs in the introduction?

**Implementation note**  
We added a frozen depth teacher to an RGB classifier and trained the student with two losses.

**Research question**  
A depth camera can help a classifier during training. What can the classifier retain when the deployed device has only an RGB camera?

**Possible opening**

> A lab can collect synchronized color and depth images of the same scene, while a deployed camera may capture only color. A classifier that depends on both views at inference cannot use this training setup directly on such a device. We therefore use the depth view to teach an RGB classifier during training. To isolate what the pairing contributes, we compare targets from the same scene with targets from other scenes in the same class.

**中文核对**　实验室能为同一场景同步采集彩色图与深度图，部署设备却可能只有普通相机。依赖双路输入的分类器很难直接部署。我们将深度信息转化为训练信号，再通过同类别内打乱配对的对照，检验同一场景的深度信息带来了什么。

The design supports an input constraint. Improved accuracy needs a baseline. Explaining that improvement requires a stronger comparison. Novelty would require a separate search of prior work.

## Figure 1 · What disappears at deployment?

![Training and deployment diagram](method.png)

**Caption.** During training, the RGB student receives label supervision and soft targets from a frozen depth teacher observing the same scene. Solid arrows carry inputs, predictions and targets. The dashed path indicates updates to the student. At deployment, the trained classifier needs only RGB.

**绘图决策**　把训练和部署上下对齐。两行学生模型位置相同，读者可以直接对照部署时消失的部分。图标表示两类概率的示意分布，不对应测量值。教师只提供监督，避免误画成深度特征直接进入学生。

**Edit the example.** Open [method.pptx](method.pptx) and select a label inside its group. The text, drawings and arrows are native objects. The [PDF](method.pdf) and [PNG](method.png) are exports. Check arrow endpoints after moving a block. Automatic reattachment after moving grouped nodes has not been tested.

### Draw a method figure from your own repository

Open your research repository in Codex. You can mention the target venue and column width if you know them.

> $top-paper Read my project, work with me on how Figure 1 should show what changes between training and deployment, then draw a few complete versions and recommend one for the paper.

**如何讨论设计**　以上面的教学案例为例，先和 Codex 讨论读者最容易误解的地方。怎样一眼看出深度教师只在训练时提供监督，部署时学生只用 RGB？Codex 默认会从[顶会论文图库](https://topconf-paper-figure-gallery.cn/)检索本领域和跨领域的相似机制，核对原文后展示参考图。你可以选一张参考训练与部署的对齐方式，另一张参考监督箭头的画法。建议最多选 3 张，也可以不选。

**如何选图**　方案敲定、素材就绪后，各设计子代理在独立上下文中构思、写提示词，用 Codex 的 `imagegen` 各画一张完整的 Figure 1。默认给出 3 版，数量可指定。主线程会检查每版的科学准确性和视觉效果，尤其关注教师的监督箭头指向哪里、部署路径还保留哪些输入，再推荐一版。选定后可按需用原生对象重建可编辑 PPT。

[Method figure workflow](../../skills/top-paper/references/method-figures.md) · [Choosing references and discussing the design](../../skills/top-paper/references/method-figure-styles.md) · [主方法图中文调用示例](../../skills/top-paper/assets/figure-prompts.md)

## Which experiment distinguishes the explanations?

Imagine a binary classifier, a fixed training split, common RGB student architecture, optimizer budget and selection rule. Evaluate one model per condition on the same 1,000 held-out images. Lighting groups are defined before comparison.

| Training condition | Student supervision | What the comparison asks |
|---|---|---|
| RGB only | Class labels | How well does the reference classifier perform? |
| Within-class shuffle | Labels plus the teacher target of a different training example from the same class | What if the same set of targets is available but the pairing is broken? |
| Paired depth | Labels plus the teacher target for the corresponding scene | Does the correct pairing improve the result over shuffling? |

For the shuffle, permute targets within each class without replacement or self-pairs. Keep the teacher fixed and use the same distillation weight in the two teacher conditions. All methods see only RGB at test time. A random shuffle may also change the difficulty of fitting the targets. The comparison tests pairing under this intervention and leaves the representation mechanism open.

## Figure 2 · What the overall score hides

![Pooled and subgroup accuracy on synthetic data](results.png)

**Caption.** Synthetic classification accuracy using RGB input at test time. Panel a shows pooled accuracy over 1,000 images. Panel b shows paired depth minus within-class shuffle in percentage points, for low light (400 images), daylight (600) and the pooled set. Each condition represents one model.

| Method | Low light | Daylight | Pooled |
|---|---:|---:|---:|
| RGB only | 280 / 400 · 70.0% | 540 / 600 · 90.0% | 820 / 1,000 · 82.0% |
| Within-class shuffle | 288 / 400 · 72.0% | 540 / 600 · 90.0% | 828 / 1,000 · 82.8% |
| Paired depth | 312 / 400 · 78.0% | 546 / 600 · 91.0% | 858 / 1,000 · 85.8% |

**Reading draft**

> With RGB as the sole test input, accuracy reached 85.8% after training with paired depth targets, compared with 82.0% for label supervision alone. Preserving the pairing improved accuracy by 3.0 percentage points over within-class shuffling. The observed gap was larger in low light (6.0 points) than in daylight (1.0 point).

**看图时值得问的三个问题**

- **为什么根据同一张图能算出 3.8 和 3.0 个百分点两种收益？** 前者以纯 RGB 为对照，后者以同类打乱为对照。两者回答的问题不同。
- **为什么不能直接平均 6 和 1？** 分组大小不同。弱光多对 24 张，日光多对 6 张，合计多对 30 张，除以 1,000 得到 3.0 个百分点。
- **能否据此断言学生学会了几何结构？** 这组计数支持描述配对条件下的差异。验证表征内容还需专门的诊断，验证分组效应的稳定性还需独立重复和相应的统计分析。

## Reproduce Figure 2 from the counts

> $top-paper Read only [results.csv](results.csv). Derive pooled accuracy from the counts. Put the three absolute rates in an aligned dot plot. In a second panel show paired depth minus within-class shuffle in both lighting groups and overall, using a common zero baseline. Preserve the sample sizes and the synthetic-data label. Deliver a caption, PDF, editable SVG and PNG preview.

[Result figure guide](../../skills/top-paper/references/result-figures.md) · [Back to the project](../../README.md)
