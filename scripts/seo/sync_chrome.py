#!/usr/bin/env python3
"""Keep the shared footer and the analytics tag the same on every page.

The footer is copied into each HTML file, so a change has to be made in all of
them. This script owns the two parts that go stale: the Global Campaigns column
and the "View all N" page counts. It also makes sure each public page loads
/site-analytics.js.

Usage: sync_chrome.py [--apply]
"""
import glob
import re
import sys

import lib
from lib import ROOT

GLOBAL = [
    ("/labels", "International Labels"),
    ("/ca/us-dj-promotion-for-canadian-artists", "Canada"),
    ("/uk/us-dj-promotion-for-uk-labels", "United Kingdom"),
    ("/india/us-dj-promotion-for-indian-artists", "India"),
    ("/africa", "Africa Hub"),
    ("/es/promocion-dj-estados-unidos", "Latin America"),
    ("/mx/promocion-musica-mexicana-eeuu", "Mexico"),
    ("/br/promocao-dj-eua", "Brazil"),
    ("/ko/us-dj-promotion-for-korean-labels", "Korea"),
]
TAG = '<script defer src="/site-analytics.js"></script>'
# Private pages and the Search Console ownership file are never counted.
NO_ANALYTICS = re.compile(r"^(admin|google[0-9a-f]+)\.html$|^for/")


def sync(rel, s, counts):
    links = "\n".join(f'        <a href="{u}">{t}</a>' for u, t in GLOBAL)
    s = re.sub(r'(<h4><a href="/labels">[^\n]*</h4>\n).*?(\s*<a class="cfooter-more" href="/labels">)',
               lambda m: m.group(1) + links + m.group(2), s, flags=re.S)
    for section, n in counts.items():
        s = re.sub(rf'(class="cfooter-more" href="/{section}">View all )\d+', rf"\g<1>{n}", s)
    if TAG not in s and "</head>" in s and not NO_ANALYTICS.search(rel):
        s = s.replace("</head>", f"    {TAG}\n</head>", 1)
    return s


def main():
    apply = "--apply" in sys.argv
    counts = {k: len(v) for k, v in lib.catalog().items()}
    n = 0
    for f in sorted(glob.glob(f"{ROOT}/*.html") + glob.glob(f"{ROOT}/*/*.html")):
        s = open(f, encoding="utf-8").read()
        new = sync(lib.rel(f), s, counts)
        if new != s:
            n += 1
            if apply:
                open(f, "w", encoding="utf-8").write(new)
    print(f"{'APPLIED' if apply else 'DRY RUN'}: footer and analytics synced in {n} files")


if __name__ == "__main__":
    main()
