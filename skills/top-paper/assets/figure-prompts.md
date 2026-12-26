# 论文绘图交接 · Three prompts for one method figure

按任务选择其中一段。先提供方法节、关键公式和目标栏宽。公开给图像模型的内容由作者选择。示例里的标签可替换为自己的术语。

## 1 · 给能读项目的 Codex

> $top-paper 请从当前方法和实际推理入口反推 Figure 1。用一句话说明读者看图后应该明白什么。选一条输入走完全程，列出每条关键连线的起点、终点、含义和生效阶段。区分训练、部署、监督、梯度和共享参数，指出最容易画错的一条线。比较两种构图，推荐更能突出思想的一种。再给一段独立可用的英文提示词，写明图幅比例、布局、准确标签、颜色语义和不能出现的连接。代码位置与冲突留在作者备注。只交付提示词和绘图依据。

## 2 · 给 ChatGPT 的图像模型

以下英文提示可直接用于虚构的双传感器项目。替换任务时同步更新科学内容、精确标签和连线。若提供参考图，说明哪张只参考构图，哪张提供真实内容。

> Create a wide two-panel scientific method diagram for a paper, about 2.45 times as wide as it is tall, on white. The main message is that depth provides training targets and the deployed classifier uses RGB alone.
>
> In the upper panel “(a) Training”, draw two aligned lanes. On the first, “RGB” feeds a trainable “RGB student”, which outputs “Class probabilities”. Split this output toward “Classification loss” and “Distillation loss”. A separate “Training label” enters only the classification loss. On the second lane, “Depth” from the same scene feeds a frozen “Depth teacher”, which produces “Soft targets” for the distillation loss. Only the RGB student receives parameter updates. Show the update with a dashed line and distinguish it from forward computation. Keep depth and teacher outputs out of the student's forward inputs.
>
> In the lower panel “(b) Deployment”, align “RGB” and the trained “RGB student” under their training counterparts. End with “Prediction”. This path contains no teacher, depth input or losses.
>
> Use deep navy text, teal for the student, orange for the teacher and quiet gray loss boxes. Keep the two views aligned, use simple consistent silhouettes of the same scene, and make the arrow junctions unmistakable. Favor readable labels at two-column paper width. Omit decorative titles, made-up metrics and unexplained symbols.

**局部修图示例**

> Keep the accepted composition, labels and colors. At the training junction, branch the student probabilities into both losses. Route the teacher targets only into the distillation loss. Keep the deployment row unchanged.

## 3 · 将选定参考图重建为可编辑 PPT

> 请按我提供的参考图与连线清单重建一张可编辑的 PowerPoint 方法图。参考图决定构图和视觉层次，方法说明决定科学含义。若两者冲突，先指出冲突并按已确认的计算路径处理。按目标图幅设置页面，逐个建立原生文本框、模块、图标和带箭头的连接线，按语义分组并命名。需要联动的箭头吸附到对应节点。公式优先保留可编辑对象，必须保留的原始照片或栅格素材单列。请避免用整张截图铺底。交付 PPTX、投稿用 PDF、预览图和英文图注，说明哪些元素可编辑、哪些仍为位图、是否验证了移动节点后的连线行为。按实际栏宽核一次文字、箭头与裁切。

For an English handoff, provide the approved reference and edge list and ask for a native PowerPoint reconstruction. Preserve the selected composition, rebuild labels, blocks and connectors separately, group them by function and document raster exceptions. Request an editable deck, publication PDF, preview and caption. Distinguish editable endpoints from verified automatic attachment.

定量图另走[结果图流程](../references/result-figures.md)。使用原始表格和统计定义生成每个点、柱和区间。
