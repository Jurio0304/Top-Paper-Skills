"""Print an SVG comparison of selected palette IDs, or the full sheet if omitted."""

import argparse
from html import escape
import json
from pathlib import Path


CATALOG = Path(__file__).resolve().parents[1] / "assets" / "method-palettes.json"
WIDTH, TOP, STEP = 1160, 110, 99


def example(colors):
    """Hold the matrix pattern and the corresponding feature groups fixed."""
    yield '<g transform="translate(832 17)" font-size="13" text-anchor="middle">'
    for i, color in enumerate(colors[:4]):
        y, x = 16 * i, 139 + 38 * i
        yield f'<text x="6" y="{y + 12}">{i + 1}</text>'
        yield f'<text x="{x + 17}" y="19">{i + 1}</text>'
        # Carry the same within-row lightness pattern into the flattened row.
        for j, opacity in enumerate((1, 0.50, 0.80, 0.36, 0.66, 0.94)):
            j = (j + 2 * i) % 6
            yield f'<rect x="{19 + 13*j}" y="{y}" width="12" height="14" fill="{color}" opacity="{opacity}"/>'
            yield f'<rect x="{x + 6*j}" y="26" width="5.5" height="22" fill="{color}" opacity="{opacity}"/>'
        yield f'<path d="M{x} 51v3h35v-3" stroke="#525761" fill="none"/>'
    yield '<path d="M104 32h25m-6-5 6 5-6 5" stroke="#373A42" stroke-width="1.6" fill="none"/>'
    yield '</g>'


def row(palette, y):
    colors = palette["colors"]
    yield f'<g transform="translate(0 {y})">'
    yield '<path d="M32 0H1128" stroke="#DBDEE2"/>'
    yield f'<text x="32" y="45" font-size="17" font-weight="bold" fill="#525964">{palette["id"]}</text>'
    yield f'<a xlink:href="{escape(palette["url"])}">'
    yield f'<text x="77" y="45" font-weight="bold" font-size="20">{escape(palette["name"])}</text>'
    yield f'<text x="77" y="68" font-size="14" fill="#525964">{escape(palette["source"])}</text></a>'
    width = 540 // len(colors)
    for j, color in enumerate(colors):
        x = 256 + j * width
        yield f'<rect x="{x}" y="17" width="{width}" height="44" fill="{color}"/>'
        yield f'<text x="{x + width/2}" y="82" text-anchor="middle" font-family="monospace" font-size="15">{color}</text>'
    yield from example(colors)
    yield '</g>'


def render(palettes):
    height = TOP + STEP * len(palettes) + 74
    yield (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="title">')
    yield '<title id="title">Coordinated palettes for method figures</title>'
    yield '<rect width="100%" height="100%" fill="white"/>'
    yield '<g font-family="Arial, Helvetica, sans-serif" fill="#202432">'
    yield '<text x="32" y="48" font-size="30" font-weight="bold">Method figure palettes</text>'
    yield '<text x="1128" y="46" text-anchor="end" font-size="16" fill="#525964">Top Paper</text>'
    for x, label in ((32, "Source"), (256, "Colors from one figure or library palette"), (832, "Matrix rows to feature groups")):
        yield f'<text x="{x}" y="91" font-size="16" font-weight="bold">{label}</text>'
    for i, palette in enumerate(palettes):
        yield from row(palette, TOP + STEP*i)
    yield f'<path d="M32 {height-74}H1128" stroke="#DBDEE2"/>'
    yield f'<text x="32" y="{height-46}" font-size="15">The example uses the first four swatches. Rows 1–4 keep the same colors and shading when laid out side by side.</text>'
    yield f'<text x="32" y="{height-20}" font-size="14" fill="#525964">P · Paper samples     L · CARTOColors selections (CC BY 4.0)     Sources and adaptations in references/method-palettes.md</text>'
    yield '</g></svg>'


def main():
    catalog = {p["id"]: p for p in json.loads(CATALOG.read_text(encoding="utf-8"))}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", type=str.upper, help="palette IDs, e.g. P2 P4 L1")
    args = parser.parse_args()
    ids = list(dict.fromkeys(args.ids or catalog))
    if any(key not in catalog for key in ids):
        parser.error("Choose from " + ", ".join(catalog))
    print("\n".join(render([catalog[key] for key in ids])))


if __name__ == "__main__":
    main()
