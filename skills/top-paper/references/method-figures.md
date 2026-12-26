# Method figures · from implementation to editable PowerPoint

Use for a method overview, diagram prompt, reference-image review or editable rebuild. Match the requested stopping point. A prompt-only task ends with copyable prompts. For a requested PowerPoint, deliver the editable file when tools permit. An author can bring an existing reference or go directly from an agreed diagram specification to native objects.

## Establish what the figure must teach

Start with the unresolved question in the introduction and the exact operation that addresses it. Write one sentence the reader should be able to repeat. Decide what kind of figure will teach it.

| Reader needs to see | Composition | Easy mistake to catch |
|---|---|---|
| Why an existing decision loses information | Same input, two aligned paths, mark the first divergence | Different inputs make the contrast ambiguous |
| Where an auxiliary signal goes | Training path above a shorter deployment path, shared positions for reused modules | A teaching signal appears to enter the deployed predictor |
| When a state update happens | Unroll two steps and separate the prediction from the subsequent update | A future observation reaches the current prediction |
| How one block transforms a representation | Overview plus one close-up keyed to the same block | An inset looks like an extra step in the forward pass |

Trace a real input through the active method or confirmed specification. For each edge record its **source, destination, payload, phase and direction**. Separate activations, supervision, gradients, parameter sharing and timeline. A latent variable in an explanation may have no executable path. Draw an unobserved quantity only if the figure makes its conceptual status explicit. Record exact public labels, symbols and spelling. Keep the private evidence map outside the image prompt.

## Codex to ChatGPT to PowerPoint

1. **Codex prepares the prompt.** Translate the edge list into visual groups. Specify the target aspect ratio from the figure slot, shortest viable labels, alignment anchors, color roles, branch points and forbidden connections. Assign each permitted reference a role such as layout, palette or scientific content. A style example contributes no new component. Use the [prompt kit](../assets/figure-prompts.md).
2. **The author generates a reference in ChatGPT.** In the author's usual workflow they select the material to share and ask the image model for a composition. Keep confidential material local unless sharing is authorized. A stylized input may illustrate a schematic. Preserve the original observations when the panel is evidence. Keep measurements and curves in the [data plotting workflow](result-figures.md).
3. **Review the reference.** Read each route with a fingertip from input to output. Check that branches reach the correct loss, forward and update arrows differ, gradients stop at the intended boundary, and math matches the source. Repair a scientific error even if the composition is beautiful. Give a focused revision prompt for the affected region. Preserve what the author selected.
4. **Rebuild editable elements.** Use a slide sized to the intended crop. Lay down common guides, then native shapes, text boxes, connectors and arrowheads. Group components by meaning and name them for later editing. Retain editable math where supported. If equations or original observations remain as embedded objects, list them and retain the source. A background screenshot with overlaid labels does not satisfy a fully editable request.
5. **Hand back a usable asset.** Supply the PPTX, a publication PDF, a preview, and a short caption. If the author wants a prompt for a later rebuild, supply that prompt and the required inputs instead. State which parts remain rasterized or untested.

## Visual craft and acceptance

Use the same hue and shape for a component everywhere it appears. Reserve the accent for the path that explains the contribution. Give supporting objects quieter strokes. Use grouping and whitespace before drawing more containers. Use line style or labels as well as color. Align repeated inputs and let the short deployment path make the missing branch visually obvious.

View the rendered figure at the real column width with its caption. Check the smallest label, arrowheads, font substitutions and neighboring panels. Verify object-level editability by inspecting the source or selecting representative text and connectors. Check whether connections follow a moved node if that behavior is required. An editable line may have fixed endpoints. Keep the distinction explicit. Recheck only the affected neighborhood after a local change.

> 请给我两份材料，一份是可以发给图像模型的英文构图提示，一份是收到参考图后用来复刻可编辑 PPT 的指令。图里的每个模块和箭头都要能对应到现有实现。本轮只给提示词。
