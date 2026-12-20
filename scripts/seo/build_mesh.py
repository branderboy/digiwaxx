#!/usr/bin/env python3
"""Add a contextual internal-link mesh to every content page.

Hub pages fixed discovery, but most content pages still had only two inbound
links (their hub and the footer). Crawlers treat a page that nothing links to
as a page nothing values.

Two strategies:

  * /promotion/ pages get a *semantic* mesh. A city page links to the genre
    hubs it covers and to other markets. A genre page links to that genre's
    section on each city page. Those are the links a reader actually wants,
    which is also what makes them worth following.
  * Every other section gets a rotating sibling window: page i links to the six
    pages after it, wrapping around. Rotating rather than picking "top" pages
    means every page receives exactly six inbound links instead of the same
    handful hoarding them all.

The block is delimited by HTML comments so re-running replaces it in place.

Usage: build_mesh.py [--apply]
"""
import os, re, sys, glob, html
import lib
from lib import ROOT
from city_content import PAGES as CITY_PAGES

START, END = "<!-- seo:mesh -->", "<!-- /seo:mesh -->"
WINDOW = 6
GENRE_HUB_SLUG = {v: k for k, v in lib.GENRE_HUBS.items()}

# Genres with no hub page of their own, mapped to the closest hub that exists,
# and hubs that share another genre's city sections.
GENRE_PARENT = {"drill": "hip-hop"}
GENRE_ALSO = {"hip-hop": ["drill"], "dancehall": ["reggae"]}


def city_genres(city):
    """Genre sections on a city page, in page order."""
    return [a for a, _, _ in CITY_PAGES[city]["sections"] if a in lib.GENRE_NAMES]


def card(href, cat, title):
    return (f'    <a class="related-card" href="{href}">'
            f'<span class="related-cat">{cat}</span>'
            f'<span class="related-t">{title}</span></a>')


def group(heading, cards):
    if not cards:
        return ""
    return (f'<section class="related">\n  <h2>{heading}</h2>\n'
            f'  <div class="related-grid">\n' + "\n".join(cards) + "\n  </div>\n</section>")


def rotate(items, i, n):
    """The n items following index i, wrapping around."""
    return [items[(i + k + 1) % len(items)] for k in range(min(n, len(items) - 1))]


def promotion_mesh(slug, cat):
    pages = cat["promotion"]
    k = lib.classify(slug)
    out = []

    def h1(s):
        return pages[s]["h1"]

    if k["kind"] == "city":
        hubs = []
        for g in city_genres(k["city"]):
            hub = GENRE_HUB_SLUG.get(g) or GENRE_HUB_SLUG.get(GENRE_PARENT.get(g))
            if hub in pages and hub not in hubs:
                hubs.append(hub)
        out.append(group("Genre Guides for This Market",
                         [card(f"/promotion/{s}", "Genre", h1(s)) for s in hubs]))
        cities = sorted(s for s in pages if lib.classify(s)["kind"] == "city")
        i = cities.index(slug)
        out.append(group("Other Markets",
                         [card(f"/promotion/{s}", "City", h1(s)) for s in rotate(cities, i, WINDOW)]))

    elif k["kind"] == "genre":
        genre = k["genre"]
        wanted = [genre] + GENRE_ALSO.get(genre, [])
        cards = []
        for city, page in CITY_PAGES.items():
            for a, heading, _ in page["sections"]:
                if a in wanted:
                    cards.append(card(f"/promotion/music-promotion-{city}#{a}", "City", heading))
        out.append(group(f"{html.unescape(lib.GENRE_NAMES[genre])} by City", cards))
        hubs = sorted(s for s in pages if lib.classify(s)["kind"] == "genre")
        i = hubs.index(slug)
        out.append(group("Other Genres",
                         [card(f"/promotion/{s}", "Genre", h1(s)) for s in rotate(hubs, i, WINDOW)]))

    elif k["kind"] == "platform":
        plats = sorted(s for s in pages if lib.classify(s)["kind"] == "platform")
        i = plats.index(slug)
        out.append(group("Other Platforms",
                         [card(f"/promotion/{s}", lib.PLATFORMS[s], h1(s)) for s in rotate(plats, i, WINDOW)]))
        cities = sorted(s for s in pages if lib.classify(s)["kind"] == "city")
        out.append(group("Promotion by Market",
                         [card(f"/promotion/{s}", "City", h1(s)) for s in cities[:WINDOW]]))

    return [x for x in out if x]


def section_mesh(section, slug, cat, label):
    pages = cat[section]
    order = sorted(pages)
    i = order.index(slug)
    sibs = rotate(order, i, WINDOW)
    return [group(f"More {label}",
                  [card(f"/{section}/{s}", label, pages[s]["h1"]) for s in sibs])]


SECTION_LABEL = {
    "answers": "Answers", "campaigns": "Campaigns", "compare": "Comparisons",
    "goals": "Goals", "guides": "Guides", "journey": "Artist Journey",
    "promote": "Services", "tools": "Tools",
}


def build_block(section, slug, cat):
    parts = (promotion_mesh(slug, cat) if section == "promotion"
             else section_mesh(section, slug, cat, SECTION_LABEL[section]))
    if section == "promotion":
        hub_name = "all cities, genres and platforms"
    else:
        hub_name = f"all {len(cat[section])} {SECTION_LABEL[section].lower()}"
    parts.append(
        f'<p class="hub-backlink"><a href="/{section}">&larr; Browse {hub_name}</a> '
        f'&middot; <a href="/university">Digiwaxx University</a></p>')
    return START + "\n" + "\n\n".join(parts) + "\n" + END


def inject(s, block):
    if START in s:
        return re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, s, flags=re.S)
    # Sit above the existing "Keep Going" block, or the CTA if there is none.
    for anchor in ('<section class="related">', '<section class="cta-block">'):
        if anchor in s:
            return s.replace(anchor, block + "\n\n" + anchor, 1)
    return s.replace("</article>", block + "\n</article>", 1)


def main():
    apply = "--apply" in sys.argv
    cat = lib.catalog()
    n = 0
    for section in lib.SECTIONS:
        for f in sorted(glob.glob(f"{ROOT}/{section}/*.html")):
            slug = os.path.basename(f)[:-5]
            if slug == "index":
                continue
            s = open(f, encoding="utf-8").read()
            new = inject(s, build_block(section, slug, cat))
            if new != s:
                n += 1
                if apply:
                    open(f, "w", encoding="utf-8").write(new)
    print(f"{'APPLIED' if apply else 'DRY RUN'}: mesh written to {n} pages")


if __name__ == "__main__":
    main()
