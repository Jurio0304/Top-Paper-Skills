"""Find public gallery records by field and mechanism, without uploading queries."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen


REPO = "https://github.com/qwdwqfwq/topconf-paper-figure-gallery"
INDEX = "https://raw.githubusercontent.com/qwdwqfwq/topconf-paper-figure-gallery/main/data/figures.json"
GALLERY = "https://topconf-paper-figure-gallery.cn/"


def normalize(text):
    return " ".join(re.findall(r"\w+", text.casefold()))


def lookup(records, queries, limit):
    # Each query is a separate search. Prefer intact phrases, then all terms.
    seen = set()
    for query in queries:
        phrase = normalize(query)
        if not phrase:
            continue
        matches = []
        terms = set(phrase.split())
        for item in records:
            title = normalize(item["title"])
            if terms.issubset(title.split()):
                matches.append((phrase not in title, len(title), item))
        if not matches:
            print(f"No title matches for {query!r}. Try shorter terms or synonyms.", file=sys.stderr)
        ranked = sorted(matches, key=lambda row: row[:2])
        unique = [item for _, _, item in ranked if item["id"] not in seen]
        for item in unique[:limit]:
            seen.add(item["id"])
            # Gallery links can redirect. Keep the upstream image and paper locators.
            print(json.dumps({
                "query": query, "title": item["title"], "venue": item["venue"],
                "year": item["year"], "pattern": item.get("pattern"),
                "gallery": GALLERY + "#f=" + quote(item["id"], safe=""),
                "image": REPO + "/blob/main/" + quote(item["image"]),
                "paper": item.get("paper") or item.get("pdf_source"),
                "figure_number": item.get("figure_number"),
            }, ensure_ascii=False))
    if not seen:
        raise SystemExit("No title matches. Try shorter terms or synonyms, or browse the gallery.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("queries", nargs="+", help="Separate quoted searches, e.g. a topic and a mechanism")
    parser.add_argument("--index", type=Path, help="Use a local copy of data/figures.json offline")
    parser.add_argument("--limit", type=int, default=4, help="Metadata hits per search before visual review")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    try:
        # Only the public index is requested. Search terms remain on this machine.
        with (args.index.open("rb") if args.index else urlopen(INDEX, timeout=20)) as source:
            records = json.load(source)
        lookup(records, args.queries, args.limit)
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as error:
        parser.error(f"Cannot read the gallery index ({error}). Check --index or use {GALLERY}")


if __name__ == "__main__":
    main()
