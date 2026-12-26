# Choosing method figure styles

Choose the **audience** for the amount of explanation, the **field** for the objects to draw and the **method** for the connections. Apply all three to every candidate. Use the author's figure slot, style choices and inspected references first. If the venue is open, infer the likely reader from the contribution and state the assumption briefly.

## Fit the reader and page

These are design options. For submission, check the actual template and current venue rules on generated artwork, disclosure and file formats before treating a candidate as final.

| Intended reader | Visual approach | What the eye should find first |
|---|---|---|
| Computer science conference, e.g. NeurIPS, ICML, ICLR, CVPR or ACL | Compact aligned path, light phase grouping, dark connectors, short operation labels. Spend the strongest accent on the changed step. | Where information changes and what reaches the output |
| Specialist journal, e.g. TPAMI or TMI | A clean overview keyed to a larger mechanism panel. Repeat identifiers across scales, align comparable branches and use equation-consistent notation. | How the key operation works and where it fits |
| Broad scientific journal, e.g. Nature or Science | Lead with the system or phenomenon in flat scientific illustration. Use thin leader lines and whitespace. Give each lettered panel one role, moving from context to mechanism to readout. | What is observed, what the method does to it and what it predicts |

At narrow width, stack stages or enlarge a single focal object and shorten labels. At full width, align related paths across the page. Use a consistent visual key for repeated components. Reinforce color with shape, line treatment or a direct label. Keep captions and venue names outside the artwork.

## Choose objects that explain the method

| Field or mechanism | Useful visual choices | Scientific boundary |
|---|---|---|
| Pure ML, optimization or theory | Open computation graph with explicit operators, a before/after representation pair or successive states on a time axis. Emphasize the changed dependency. | Label dimensions only when known. Distinguish a shared weight from data flow and a concept sketch from a measured trajectory. |
| Vision, geometry or multimodal learning | Aligned views of the same subject, patch grids, modality lanes meeting at the actual fusion point or a shared viewpoint across transforms. | Keep identity and coordinates consistent. Preserve real outputs and masks whenever they serve as evidence. |
| Language, retrieval or agents | Follow a short allowed span through token groups, retrieved context or a tool exchange. Pair an input strip with its changed representation. | Separate context from targets. Show a return path and exit only for a real loop. |
| Biomedical or clinical AI | Simplified source illustration, observation modality, computation and predicted endpoint. For longitudinal work, align visits and mark the prediction time. For a cohort question, use a separate inclusion and grouping flow. | Separate observed data, estimates and outcomes. Keep future observations out of prediction. Use verified records for counts and clinical evidence. |
| Neural decoding or physiological signals | Align the recording schematic, channel-by-time grid, available window and decoded output. Mark the decision time when timing matters. | Keep sensor space distinct from learned features. Source waveforms from recordings and distinguish offline alignment from online access. |
| Biological mechanism | Place simplified entities in their relevant spatial compartments. Use a keyed close-up for a change of scale and distinguish relation types with labeled marks. | Draw only supported relations. A model association alone supplies no biological causal arrow. |
| Systems, robotics or online processing | Separate actors or devices into lanes. Follow messages across boundaries or show the sensing, decision and feedback cycle with ordered states. | Distinguish control from payload, and current state from subsequent updates. |

For a hybrid project, combine only the parts that meet at a verified interface. In biomedical AI, a specialist ML audience may need the operator at center with the measurement as input. A clinical audience may need observation timing and the predicted endpoint at center with the same operator in a keyed inset.

## Make the set worth comparing

Pick complementary treatments that fit the same field and page. Start with the clearest overview, then choose alternatives that explain the hardest part in different ways. Each image should stand alone. Vary at least two of **reading order, visual representation, grouping and focal scale**. If two plans would look identical in grayscale at thumbnail size, change one before generating.

| Treatment | Composition and visual detail |
|---|---|
| Minimal computation graph | Follow the input through real splits and merges. Use an open white field, charcoal right-angle connectors, small operator symbols and one high-contrast accent on the changed path. |
| Illustrated mechanism | Make the transformed object the largest element. Arrange token strips, feature grids or simplified structures around it with pale grouping fills. Tie a small overview to the enlargement with a fine leader without an arrowhead. |
| Aligned comparison | Place verified phases or conditions in parallel lanes. Align shared objects, mute common operations and highlight the first divergence with a label and a distinct outline. |
| Scientific overview | Anchor the page with a flat illustration of the system or measurement context. Use sparse direct labels and smaller lettered panels for the mechanism and readout, with consistent silhouettes across scales. |
| State sequence | Repeat a common frame or coordinate system across ordered states. Mark the changing object at each step, annotate the transition between frames and separate later feedback from the current decision. |

For a fixed style, preserve its visual conventions across layouts. Never add a comparator, sensor, clinical setting or feedback loop just to diversify the set. Return to [generation and inspection](method-figures.md).

## Open-source design references

- [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills/blob/4c17b3ec21c9514985989f1a35fb8000c3f982c1/ccf-visual-composer/references/adaptive-architecture-style.md) informs structure and visual objects. [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/b11b2078ec7c7d8b44c27e1da227f73369fa3684/skills/paper-illustration/SKILL.md#L119-L162) informs conference layouts and [CCF-A-Skills](https://github.com/kay-kuo/CCF-A-Skills/blob/4fa8f334b194f96f5e3c54414d026c8a4172dbab/skills/ccf-figure-table/static/artifact_blueprints.md#L3-L13) the quick reader check.
- [PaperVizAgent](https://github.com/google-research/papervizagent) separates content planning, styling and critique. The [ML](https://github.com/llmsresearch/paperbanana/blob/main/data/guidelines/methodology_style_guide.md) and [NLP](https://github.com/llmsresearch/paperbanana/blob/main/data/guidelines/acl/methodology_style_guide.md) guides in llmsresearch/paperbanana illustrate different visual vocabularies.
- [LGW Lab](https://github.com/lgwrightlab/schematic-figure/blob/main/.claude/skills/schematic-figure/SKILL.md) informs scientific insets and panel hierarchy. [sciglyph](https://github.com/GuoCheng24/sciglyph) and [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-schematics/references/iterative_refinement.md) illustrate field-specific symbols, cohort flows and relation labels.
