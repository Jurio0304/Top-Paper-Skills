# Independent designers for the same Figure 1

Use only after the [author discussion](method-figures.md) has settled the design and materials. The lead coordinates. A designer performs the assigned task only and returns to the lead.

## What the lead hands over

Use one fresh context per candidate. In Codex use `spawn_agent` with `fork_turns="none"` when available. Give a designer the path to this guide, their task, a unique output name and a self-contained brief. Keep repository exploration, rejected drafts, sibling prompts and chat history with the lead. If concurrency is limited, launch independent designers in waves. Carry forward only the approved constraints and which visual approaches are already covered.

| Include in the brief | What to convey |
|---|---|
| Reader and scientific message | The constraint, the idea, what the reader should see change, and what would overstate the evidence |
| Complete method | Required inputs, central operation, outputs, boundaries, verified dependencies, relevant supervision or objectives and the tempting false connection |
| One explanatory detail | The transformation, contrast or example that makes the principle visible. Indicate which features must stay aligned across views |
| Author decisions | Approved and rejected directions, audience, print slot, language, terms, symbols and any fixed layout elements |
| Materials | Approved reference IDs with accessible sources, what each may inform, material that must be retained verbatim and what must stay local |
| Delivery | Candidate ID, permitted tools and output path, version budget and what to report |

Separate factual invariants from design freedom. Give different designers different open design questions or reference roles where the author allows it. Leave sufficient freedom to invent a visual solution. Avoid prescribing one palette, aspect ratio, font, amount of whitespace or set of panels across the batch unless the author or destination requires it.

## Two short assignments per designer

1. **Concept first.** Each designer independently proposes the first thing a reader will see, the visual relationship that explains the innovation, the reading order and how the full method fits. Return a short concept to the lead before rendering. The lead compares concepts as unlabeled silhouettes and by what they teach. If two use the same composition with swapped labels or colors, ask one to rethink the spatial structure or representation. If they split the method into chapters, restore the full scope in each. Preserve any deliberately fixed aspects of the brief.
2. **Draw one complete candidate.** Resume that designer with the agreed concept. The designer writes the full image instruction and uses the `imagegen` skill with the built-in `image_gen` tool in its own context. In Codex use `followup_task` for an idle designer. Return the image or real saved path, visual rationale, reference roles, unclear points and any known defect to the lead. Never spawn further designers from a design assignment.

## Writing the image instruction

Write a self-contained prompt **entirely in English**. Translate feedback and check the assembled text, including labels, reference descriptions, edits, retries and prompt-only deliveries. Keep symbols, equations and identifiers exact. For non-English labels, reserve space and typeset them separately.

Use as much detail as the figure needs. Explain the scientific idea, the visual hierarchy and what the reader follows before specifying geometry. Give the central mechanism enough room to show its internal change. A shared state could visibly persist through several transformations. A hierarchy could change scale while retaining the same highlighted positions. Use forms suited to the specific mechanism.

Specify essential labels and connections accurately. Keep illustrative annotations distinct from forward paths. Use an equation or a compact example when it makes an abstract choice visible. Reduce incidental dimensions, training settings and repeated notes before removing explanatory detail. A row of module names alone rarely shows why the method works.

After describing the design, give the chosen [color mapping](method-palettes.md) in a short English sentence. For a recolor, keep the approved artwork as the edit target. Preserve its composition, matrices, cell patterns, labels, links and scientific detail.

Inspect assigned references visually. Respect their approved roles. Use a permitted input image only when supported by the active tool and authorized for that purpose. For an edit, inspect the local target with `view_image` first. For text-only generation, describe the chosen visual principles in the prompt. Report which references were actually supplied to the tool and which informed the design by inspection alone.

Use one built-in call for each new candidate. Keep private code, local paths, identifiers and participant records out of image prompts. Preserve authentic observations for later assembly and [plot data separately](result-figures.md). Never generate plausible substitutes for measured results. A real example must be traceable, otherwise label any permitted schematic clearly.

## Capability limits

If designers can plan but only the lead can render, the lead can execute each independent prompt separately, preserving the design differences. If fresh contexts are unavailable, disclose the limitation and offer separate design passes in one context. Honor explicit requirements for isolated agents. When `imagegen` fails or is unavailable, report the gap and return successful work. A CLI or API fallback requires explicit opt-in and a configured key. Keep prompts internal unless the author requests them. Never claim separate agents, viewed references, completed images or an independent review without evidence.
