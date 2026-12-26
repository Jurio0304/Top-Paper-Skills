# Method figures from the author's repository

For a new overview, architecture or mechanism figure, generate **three independent images** unless the author specifies a count or lists the exact variants. “Figure 1” identifies the slot. With a single style preference, vary the composition within that style. For an edit, work only on the designated version. For an outline, critique, text-only prompt or skill maintenance, skip image generation.

## Trace the method once

1. Identify the author's target project and version. Read the active entry points, resolved configuration and relevant model, training and inference code. Use the manuscript, equations and caption for terminology. Follow one input through the enabled path, including any branch that exists only during training. A static trace usually suffices.
2. State the one operation or decision the reader should remember. Keep a local record of the essential nodes, exact labels and each connection's **source, destination, direction, payload and phase**. Distinguish computation, supervision, parameter sharing, gradients and time. Note the most plausible wrong connection and explicitly exclude it from every version.
3. Resolve discrepancies against the target version. If the author supplied a specification alone, draw from it and identify that basis. If the source or a consequential choice is missing, ask only for that detail. Never substitute a bundled demo, fictional case or another project for the author's method.

## Generate the alternatives directly

Choose [compositions for the audience and field](method-figure-styles.md). Use the target slot's aspect ratio, manuscript language and approved visual references. Keep the scientific claim, labels, input availability and dependencies fixed. A reference may supply layout or appearance. Only verified method evidence can supply a new connection.

Use Codex `imagegen` with the built-in `image_gen` tool, **one call per candidate**. Compose each request internally from the shared facts, its own reading order and visual treatment, verbatim labels, line meanings and forbidden connections. Request one complete, stand-alone figure per call. A figure can contain several panels. Keep alternative designs in separate files. Proceed directly to images without a prompt handoff, browser step or style approval unless requested.

Send only permitted schematic content. Keep source paths, private code, identifiers and raw participant records local. Preserve original observations in evidence panels. Reserve space for real scans, traces, examples or [data plots](result-figures.md) and place the verified originals during assembly. Never generate measurements or plausible substitutes for observed evidence.

If the tool is unavailable or a call fails, return any successful candidates and identify the gap. CLI generation requires explicit opt-in and a configured API key. Keep the built-in route free of key setup. Supply a text prompt only on request.

## Inspect and deliver

- Inspect each rendered image. Follow every essential edge in both the figure and the implementation. Check junctions, arrowheads, loss targets, gradient stops, update order, symbols and spelling. Check label size, contrast, cropping and panel order at the intended width. Disclose any unverified fit.
- Repair a specific defect with a focused image edit. Inspect a local edit target with `view_image` first. Preserve the accepted layout and unaffected paths, then recheck the changed region. Flag unresolved errors and exclude affected drafts from the recommendation.
- Show each candidate with a short style name and its reading advantage. Recommend the clearest accurate version for the target audience and give a concise caption.
- For project work, save every requested variant to the author's chosen location, the project's existing figure directory or, by default, `figures/`. Use distinct names such as `method-overview-v1.png` and preserve existing figures and manuscript references unless replacement is requested. Link only files actually saved. For previews, show images inline. If the host exposes only inline images, show them and flag the missing local copies.

## Editable PowerPoint on request

Start from a selected design, a supplied reference or the verified method itself. A native-only request can go straight to editable objects. Size the slide to the intended crop. Rebuild text, modules, symbols and connectors separately, group by function and name the groups. Keep math editable where supported. Retain original observations and list raster exceptions. A flattened image inside a slide or PDF remains a bitmap.

Deliver the PPTX, PDF, preview and caption. Check representative text and connector objects as well as the rendered paths. If the author needs attached endpoints, verify that moving a node moves its connectors and report any untested behavior.

[中文调用示例](../assets/figure-prompts.md)
