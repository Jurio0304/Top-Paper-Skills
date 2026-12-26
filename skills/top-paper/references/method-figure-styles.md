# Finding and discussing visual references

Use this during the [lead's design conversation](method-figures.md), before any generation prompt. Study how a figure makes a claim visible. A conference name alone leaves the composition, density and visual language open.

## Find precedents worth seeing

1. **Start with the author's material.** Inspect supplied drawings, previously liked figures, rejected versions and the intended page slot. Identify what the author liked or rejected and whether it applies here. Respect a request to use only supplied material or stay offline.
2. **Search the [Top-Conf Figure Gallery](https://topconf-paper-figure-gallery.cn/)** by default. Run separate searches for the research problem and for the key operation or relationship. A representation shared across conditions can have a useful precedent in a different field. For a language task with several plausible outputs, also look for ways other disciplines depict uncertainty or decisions over sets. Use public terms, keep unpublished material private, and leave manuscript uploads and third-party generation services out of the search.
3. **Broaden deliberately.** Try synonyms or a different venue. The gallery's `conceptual`, `framework`, `architecture` and `pipeline` tags describe visual functions. Treat them as search filters. Where the gallery has little field coverage, look at original papers from the target community, including biomedical or specialist journals. Keep a cross-field example only if the author can see a useful transferable relationship.
4. **Inspect actual figures.** Open the gallery entry and check the figure against the original paper and caption. Look at the whole image first, then the mechanism at readable scale. Record title, venue, year, source link and the figure or page if verified. A gallery entry can feature a later figure. Skip unverified candidates and near-duplicates. Rankings, thumbnails without context and titles alone cannot establish fit.

### If the gallery needs JavaScript

The [public index](https://github.com/qwdwqfwq/topconf-paper-figure-gallery/blob/main/data/figures.json) is searchable without sending project text to the gallery. With Python 3, run the optional [metadata search](../scripts/find_figure_references.py) from the installed skill directory. Replace the sample terms with the project's field and a mechanism. Run separate quoted queries together.

```sh
python3 scripts/find_figure_references.py "neural decoding" "in-context learning" --limit 4
```

The helper reads the public JSON index once and matches title words locally. For offline search add `--index /path/to/figures.json`. Results are leads per query, including links to the gallery, image and original paper. If a gallery link redirects to the homepage, use the original paper or image link. Inspect the relevant visual before recommending it. Use existing browser or repository tools if Python is unavailable. If no examples can be viewed, say so, offer accessible sources or author-provided figures, and let the author decide whether to proceed without references.

## Invite a real visual decision

Present a short, numbered selection, usually two or three genuinely distinct figures. Show an allowed preview where possible or a direct, usable link to each figure alongside its paper. For each one explain what the eye sees first, **one transferable design idea**, how that idea would express this project's method, and what could mislead if copied. Include a recommendation and its tradeoff. A list of paper titles alone leaves the author to do the design work.

Ask which elements to adopt, avoid or combine. Recommend selecting **at most three reference figures in total**, including any supplied by the author. Zero is fine. If many are proposed, help prioritize them. Record separate roles such as layout, visual treatment of an operator, or color semantics. The number of selected sources is independent of the number of final candidates. Preserve attribution in the design notes and create original artwork. An example contributes no scientific fact to the current method.

For instance, ask a question grounded in the actual visible difference between two references.

> A 图通过逐级收窄的模块展示压缩，读者能一眼看到层级。B 图让同一个样本贯穿前后两种决策，更容易看出旧方法丢掉了什么。你希望主图先讲清哪一点？也可以只借用 A 的层级关系。图里还有哪个机制必须展开，或者哪种画法你希望避开？

## Decide which details deserve space

- Let the overall geometry convey a research idea. A shared object can anchor several views. Changes of scale, alignment or grouping can show what is retained or lost. A figure should remain identifiable as this method when its name is covered.
- Give the central operation enough internal structure for a reader to infer how it works. A distribution, a preserved subset, a contrast on the same input or an objective may be more useful than several extra module labels. Keep implementation-only settings outside the main figure unless they define the method.
- Choose the visual vocabulary from the scientific objects. For biological and neural work, separate the observed signal, the algorithm's representation and the estimate. For learned systems, distinguish information, supervision and parameter updates. Preserve temporal availability and causal limits.
- Follow approved print constraints. Let the figure's content determine aspect ratio, focal scale, type, color and reading direction when the author leaves them open. Do not force one conference template across projects.

Return the author's decisions and material status to the [lead](method-figures.md) before independent design begins.

## Open-source design references

- [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills/blob/4c17b3ec21c9514985989f1a35fb8000c3f982c1/ccf-visual-composer/references/adaptive-architecture-style.md) informs structure and visual objects. [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/b11b2078ec7c7d8b44c27e1da227f73369fa3684/skills/paper-illustration/SKILL.md#L119-L162) informs conference layouts and [CCF-A-Skills](https://github.com/kay-kuo/CCF-A-Skills/blob/4fa8f334b194f96f5e3c54414d026c8a4172dbab/skills/ccf-figure-table/static/artifact_blueprints.md#L3-L13) the quick reader check.
- [PaperVizAgent](https://github.com/google-research/papervizagent) separates content planning, styling and critique. The [ML](https://github.com/llmsresearch/paperbanana/blob/main/data/guidelines/methodology_style_guide.md) and [NLP](https://github.com/llmsresearch/paperbanana/blob/main/data/guidelines/acl/methodology_style_guide.md) guides in llmsresearch/paperbanana illustrate different visual vocabularies.
- [LGW Lab](https://github.com/lgwrightlab/schematic-figure/blob/main/.claude/skills/schematic-figure/SKILL.md) informs scientific insets and panel hierarchy. [sciglyph](https://github.com/GuoCheng24/sciglyph) and [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-schematics/references/iterative_refinement.md) illustrate field-specific symbols, cohort flows and relation labels.
