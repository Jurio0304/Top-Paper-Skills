# Color in a method figure

Start with the scientific idea, the composition and the objects the reader needs to follow. Fit color to those decisions. A request to change colors preserves the approved figure, including matrix dimensions, cell patterns, equations, connections and visual hierarchy.

## Choose a set

Use the paper's existing conventions or the author's choice first. If color is open, show two or three rows of the [palette sheet](../assets/method-palettes.png) alongside the proposed design. Recommend one by naming the relationship it makes easier to follow. Keep this in the existing conversation. When the author delegates, choose directly.

Each row contains colors that appear together in **one figure or one library palette**. Look for a similar use of color in the inspected papers. A new combination from another verified figure is welcome. Record its source and sample solid fills away from antialiased edges. A preference for olive, blue or another hue can guide one member of a set. Avoid automatically repeating a familiar teal, blue, violet and orange combination. Every hue family remains available.

- **Identities.** Choose distinct hues for groups readers need to match across views. Keep their order and use the same hue wherever an identity recurs. Choose the subset that fits the method. The four groups on the sheet are an illustration.
- **Values.** Preserve gradients, masks, signs and relative intensities. If a matrix already encodes values, put group colors on its existing headers, outlines or linked marks. Keep a shared scale for comparable values. See [ColorBrewer's scheme types](https://colorbrewer2.org/learnmore/schemes_full.html).
- **Scale.** Try P2 or P4 on small cells and L1 on fine marks. P5–P7 suit larger fills with dark labels. Check the target width. Keep colors visible, with labels, position or shape as additional cues. If an identity fades, adjust the shade or contrast locally.

## Send only the chosen mapping

The lead gives each designer the agreed object-to-color mapping or leaves the choice to them. Keep the complete method description. Replace conflicting old color words everywhere, including negative instructions. End with a brief English mapping. Keep palette names, IDs, credits and the author's discussion outside the model prompt. Credit the sources in the accompanying notes.

Example for four existing groups using P2, after the design is settled:

> Apply cornflower blue #91ACE0, butter yellow #FEE695, rose #EF949E and leaf green #ACD78E to groups 1–4 respectively, carrying each hue from its time interval through its projected matrix row to its matching feature block.

For an edit, compare the result with the approved image. Check that every correspondence, glyph and within-group pattern survived. Treat hex values as rendering targets. Verify the exported colors before claiming an exact match.

## Preview and provenance

[Full sheet](../assets/method-palettes.svg) · [PNG](../assets/method-palettes.png) · [Source links and hex values](../assets/method-palettes.json)

From the skill folder, run the [offline helper](../scripts/preview_palettes.py) with Python 3. Save to a fresh path outside the skill. With no IDs it prints the full sheet. If SVG is unavailable, show the PNG and name the relevant rows.

```sh
python3 -B scripts/preview_palettes.py P2 P4 L1 > /path/to/palette-options.svg
```

The paper samples come from solid regions of embedded images or PDF drawing colors rounded to 8-bit RGB. The selections, ordering, example assignments and tints on the sheet are local adaptations. Original uses are listed below. These examples imply no venue-wide preference.

| ID | Original figure | Where the colors appear together |
|---|---|---|
| P1 | Liu et al., [SARMAE, Fig. 3](https://arxiv.org/pdf/2512.16635#page=5) | SAR and optical patch tokens, decoder outputs, loss markers and backbone |
| P2 | Li et al., [Earth2Ocean, Fig. 4](https://arxiv.org/pdf/2511.07923#page=4) | Colored visual tokens and the yellow text encoder |
| P3 | Zhu et al., [FoldMoE, Fig. 6](https://aclanthology.org/2025.acl-long.186.pdf#page=5) | Three token batches retain their colors through a pale blue buffer |
| P4 | Yang et al., [CoMo, Fig. 1](https://arxiv.org/pdf/2505.17006#page=3) | Frame tokens, motion model lettering, latent tokens and a training symbol |
| P5 | Azabou et al., [POYO, Fig. 1](https://proceedings.neurips.cc/paper_files/paper/2023/file/8ca113d122584f12a6727341aaf58887-Paper-Conference.pdf#page=3) | Input and query tokens, attention blocks, time bands and readout |
| P6 | Huang et al., [Cat-MoD, Fig. 4](https://aclanthology.org/2026.acl-long.1213.pdf#page=4) | Explorer and guide tokens, routing, attention and feed-forward blocks |
| P7 | Vaswani et al., [Transformer, Fig. 1](https://papers.nips.cc/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=3) | Corresponding operators use the same fills across both stacks |

[Colour Atlas](https://github.com/voidvein/Awesome-Colour-Atla/blob/097c7b55e88efd5717f87af640e781b347f4d1ff/dist/palettes.json) and [PaperFig Hub](https://github.com/492579299Chen/PaperFig-Hub/blob/main/data/catalog.json) helped locate the CVPR and ACL examples. The linked papers are the source of the sampled values.

L1–L3 are reordered selections from CARTO's [Antique, Safe and Pastel](https://github.com/CartoDB/CartoColor/blob/master/src/carto.ts) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retain that credit when sharing adaptations. Check legibility for the actual use, including selections from Safe.
