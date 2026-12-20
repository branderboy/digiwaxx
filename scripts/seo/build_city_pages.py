#!/usr/bin/env python3
"""Build the 11 city and regional pages and retire the 45 they replace.

For every page in city_content.py this writes /promotion/music-promotion-<key>.
For every slug in lib.MERGED it then
  - deletes the old HTML file
  - adds a permanent redirect to vercel.json
  - repoints every link on the site at the new page, keeping the genre or city
    section as the #anchor so the reader lands on the right part

Safe to run twice. Run before build_hubs and build_mesh (build.sh does).

Usage: build_city_pages.py [--apply]
"""
import datetime
import glob
import html
import json
import os
import re
import sys

import lib
from lib import ROOT, SITE
from city_content import PAGES

TODAY = os.environ.get("SEO_BUILD_DATE") or datetime.date.today().isoformat()
TITLE_MAX, DESC_MIN, DESC_MAX = 60, 140, 160
TAG = re.compile(r"<[^>]+>")

CARD_LABEL = {"guides": "Guides", "promote": "Services", "goals": "Artist Goals",
              "campaigns": "Campaigns", "answers": "Answers", "promotion": "Promotion",
              "tools": "Tools", "es": "Global Campaigns"}


def plain(s):
    return html.unescape(TAG.sub("", s))


def check():
    errors, seen = [], {}
    for key, p in PAGES.items():
        t, d = html.unescape(p["title"]), html.unescape(p["desc"])
        if len(t) > TITLE_MAX:
            errors.append(f"{key}: title {len(t)} chars")
        if not DESC_MIN <= len(d) <= DESC_MAX:
            errors.append(f"{key}: description {len(d)} chars")
        for v in (t, d, p["h1"]):
            if v in seen:
                errors.append(f"{key}: repeats text from {seen[v]}")
            seen[v] = key
        for rel in p["related"]:
            if not os.path.exists(f"{ROOT}/{rel}.html"):
                errors.append(f"{key}: related page missing: {rel}")
        text = json.dumps(p, ensure_ascii=False)
        if "\u2014" in text or "\u2013" in text:
            errors.append(f"{key}: dash used as punctuation")
    for old, (key, anchor) in lib.MERGED.items():
        ids = {s[0] for s in PAGES[key]["sections"]}
        if anchor and anchor not in ids:
            errors.append(f"{old}: {key} has no #{anchor} section")
    return errors


def h1_of(rel):
    s = open(f"{ROOT}/{rel}.html", encoding="utf-8").read()
    return re.sub(r"\s+", " ", TAG.sub("", re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))).strip()


def published(path):
    """Keep the date the URL first went live. New URLs get today."""
    if os.path.exists(path):
        m = re.search(r'"datePublished":"([^"]+)"', open(path, encoding="utf-8").read())
        if m:
            return m.group(1)
    return TODAY


def render(p, url, section=("Promotion", "/promotion")):
    path = f"{ROOT}{url}.html"
    nav, footer = lib.chrome()
    org = {"@id": f"{SITE}#organization"}
    article = {"@context": "https://schema.org", "@type": "Article",
               "headline": plain(p["h1"]), "description": plain(p["desc"]), "url": SITE + url,
               "image": f"{SITE}/assets/share-card.png", "datePublished": published(path),
               "dateModified": TODAY, "author": org, "publisher": org}
    crumbs = lib.breadcrumb_ld([("Digiwaxx", "/"), ("University", "/university"),
                                section, (plain(p["h1"]), url)])
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": plain(q),
         "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in p["faq"]]}
    head = lib.head(p["title"], p["desc"], url, "article", (article, crumbs, faq))

    sections = "\n\n".join(
        f'<section class="body-section"{f" id={chr(34)}{a}{chr(34)}" if a else ""}>\n'
        f"  <h2>{h}</h2>\n" + "\n".join(blocks) + "\n</section>"
        for a, h, blocks in p["sections"])
    questions = "\n".join(
        f'  <details><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>'
        for q, a in p["faq"])
    cards = "\n".join(
        f'    <a class="related-card" href="/{rel}"><span class="related-cat">'
        f'{CARD_LABEL[rel.split("/")[0]]}</span><span class="related-t">{h1_of(rel)}</span></a>'
        for rel in p["related"])
    return f"""{head}
<body>

{nav}
<main class="cmain">
  <div class="breadcrumb">
    <a href="/">Home</a> / <a href="/university">University</a> / <a href="{section[1]}">{section[0]}</a>
  </div>
  <article>
    <h1>{p["h1"]}</h1>
    <p class="page-question">{p["question"]}</p>

<div class="quick-answer">
  <p class="qa-label">Quick Answer</p>
  <p class="qa-text">{p["answer"]}</p>
</div>
<p class="long-answer">{p["intro"]}</p>

{sections}

<section class="faq">
  <h2>Frequently Asked Questions</h2>
{questions}
</section>

<section class="related">
  <h2>Keep Going</h2>
  <div class="related-grid">
{cards}
  </div>
</section>

<section class="cta-block">
  <p class="cta-kicker">Ready?</p>
  <h2>Submit your record to Digiwaxx.</h2>
  <p class="cta-sub">Your music in front of 30,000+ club, radio and mixshow DJs, the network that has been breaking records since 1998.</p>
  <a class="cta-btn" href="/#pricing">Promote My Record &rarr;</a>
  <p class="cta-tiers">Starter $175 &middot; Elite $199, one-time payment, no contracts.</p>
</section>
  </article>
</main>

{footer}
</body>
</html>
"""


def repoint(s):
    """Send links to retired pages at the page and section that replaced them."""
    def sub(m):
        key, anchor = lib.MERGED[m.group(2)]
        site = m.group(1) or ""
        # JSON-LD and other full URLs take the bare page, links take the section.
        return f"{site}/promotion/music-promotion-{key}" + (f"#{anchor}" if anchor and not site else "")
    slugs = "|".join(sorted(map(re.escape, lib.MERGED), key=len, reverse=True))
    return re.sub(rf"({re.escape(SITE)})?/promotion/({slugs})(?![a-z0-9-])",
                  sub, s)


def drop_university_cards(s):
    """university.html lists every page once: drop retired cards, add new ones."""
    for old in lib.MERGED:
        s = re.sub(rf'[ \t]*<a class="related-card" href="/promotion/{re.escape(old)}">.*?</a>\n', "", s)
    for key, p in PAGES.items():
        href = f"/promotion/music-promotion-{key}"
        new = (f'    <a class="related-card" href="{href}"><span class="related-cat">Promotion</span>'
               f'<span class="related-t">{p["h1"]}</span></a>\n')
        pat = re.compile(rf'[ \t]*<a class="related-card" href="{href}"><span class="related-cat">Promotion.*?</a>\n')
        if pat.search(s):
            s = pat.sub(lambda _: new, s, count=1)
        else:
            last = list(re.finditer(r'[ \t]*<a class="related-card" href="/promotion/music-promotion-[^\n]*\n', s))[-1]
            s = s[:last.end()] + new + s[last.end():]
    return s


def redirects(cfg):
    rest = [r for r in cfg["redirects"] if r["source"].rsplit("/", 1)[-1] not in lib.MERGED]
    return rest + [{"source": f"/promotion/{old}",
                    "destination": f"/promotion/music-promotion-{key}", "permanent": True}
                   for old, (key, _) in lib.MERGED.items()]


def main():
    apply = "--apply" in sys.argv
    errors = check()
    if errors:
        raise SystemExit("\n".join(errors))

    wrote = 0
    for key, p in PAGES.items():
        path = f"{ROOT}/promotion/music-promotion-{key}.html"
        new = render(p, f"/promotion/music-promotion-{key}")
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if old and lib.prose(old) == lib.prose(new):
            continue
        wrote += 1
        if apply:
            open(path, "w", encoding="utf-8").write(new)

    gone = [f for f in (f"{ROOT}/promotion/{s}.html" for s in lib.MERGED) if os.path.exists(f)]
    if apply:
        for f in gone:
            os.remove(f)

    uni = f"{ROOT}/university.html"
    s = open(uni, encoding="utf-8").read()
    new = drop_university_cards(s)
    if apply and new != s:
        open(uni, "w", encoding="utf-8").write(new)

    links = 0
    for f in sorted(glob.glob(f"{ROOT}/*.html") + glob.glob(f"{ROOT}/*/*.html")):
        s = open(f, encoding="utf-8").read()
        new = repoint(s)
        if new != s:
            links += 1
            if apply:
                open(f, "w", encoding="utf-8").write(new)

    vj = f"{ROOT}/vercel.json"
    cfg = json.load(open(vj, encoding="utf-8"))
    cfg["redirects"] = redirects(cfg)
    if apply:
        open(vj, "w", encoding="utf-8").write(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")

    print(f"{'APPLIED' if apply else 'DRY RUN'}: {wrote} pages written, {len(gone)} retired, "
          f"links repointed in {links} files, {len(lib.MERGED)} redirects")


if __name__ == "__main__":
    main()