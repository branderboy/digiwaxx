#!/usr/bin/env python3
"""Build /promote/promote-my-music and retire the four pages it replaces.

The single, EP, album and mixtape pages shared about half their wording and
Google had indexed none of them. This writes one page with a section for each
format, adds permanent redirects, and repoints every link at the right section.

Safe to run twice. Runs first in build.sh, because the city pages link here.

Usage: build_release_page.py [--apply]
"""
import glob
import json
import os
import re
import sys

import lib
from lib import ROOT, SITE
from build_city_pages import DESC_MAX, DESC_MIN, TITLE_MAX, plain, render

URL = "/promote/promote-my-music"
OLD = {f"promote-my-{k}": k for k in ("single", "ep", "album", "mixtape")}

PAGE = {
    "title": "Promote My Music: Single, EP, Album or Mixtape | Digiwaxx",
    "desc": "Choose the right plan to promote your music. See which songs to send DJs, when to "
            "send them and what it costs for a single, EP, album or mixtape.",
    "h1": "Promote My Music",
    "question": "How do I promote a single, EP, album or mixtape to DJs?",
    "answer": "Send DJs one song at a time, even when you made twelve. Pick the record that works loudest in a "
              "room, get a clean version and an instrumental ready, and send it about two weeks before release. "
              "An EP or album gets a second push later with a second song.",
    "intro": "You finished the music and now you have to decide what to push. DJs don't play projects. They play "
             "records. So the plan depends on what you are releasing and which song you lead with.",
    "sections": [
        ("single", "Promoting a Single", [
            "<p>A single is the simplest campaign because the choice is already made. Send it one to two weeks before "
            "release so DJs have it when listeners start looking for it. If the song is already out, send it anyway. "
            "DJs care whether a record works, and an older release date doesn't stop them.</p>",
            "<p>Plan the weeks after release before you start. The <a href=\"/campaigns/60-day-release-plan\">60 day "
            "release plan</a> lays out what to do each week so the push doesn't end on day one.</p>"]),
        ("ep", "Promoting an EP", [
            "<p>Treat an EP as two single campaigns that share a cover. Send the lead track two weeks before the EP "
            "comes out. Send the second track four to six weeks later, when the first wave has slowed and you need a "
            "new reason to reach people.</p>",
            "<p>If the songs don't share a sound or a story, you may be better off releasing them as separate singles. "
            "Read <a href=\"/guides/how-many-songs-should-i-release\">how many songs to release</a> before you "
            "commit.</p>"]),
        ("album", "Promoting an Album", [
            "<p>Most albums get one big day and then go quiet. Choose one or two songs a DJ can play tonight and run "
            "those for eight to twelve weeks. The rest of the album is what new listeners find when they come "
            "looking.</p>",
            "<p>Albums also give a writer something to cover. Elite includes an artist write-up on Digiwaxx.com, which "
            "suits a full project better than a single song.</p>"]),
        ("mixtape", "Promoting a Mixtape", [
            "<p>Mixtapes came out of DJ culture, so DJs are the natural first stop. Pick the one or two hardest "
            "records and send clean edits with instrumentals, since DJs and other artists use the instrumental for "
            "freestyles and blends.</p>",
            "<p>Check your samples first. Beats you don't have rights to can be pulled from Spotify and Apple Music. "
            "Many artists put the full tape on <a href=\"/promotion/audiomack-promotion\">Audiomack</a> and YouTube "
            "and keep the cleared records for the main services.</p>"]),
        (None, "Which Song Should You Send First?", [
            "<p>Play your top three for someone who hasn't heard them, at volume, with no introduction. The right one "
            "gets a reaction before the first hook ends. It also needs an intro a DJ can mix and a clean version that "
            "doesn't leave holes in the verse.</p>",
            "<p>Your favorite song may not be the one that works in a club. Send the one that does.</p>"]),
        (None, "What You Send and What You Get", [
            "<p>Have links ready for the clean version, the original and the instrumental, plus your cover art. "
            "Digiwaxx takes links, not file uploads.</p>",
            "<ul>\n<li><strong>Starter, $175:</strong> your record goes to the Digiwaxx network of 30,000+ club, "
            "mixshow and radio DJs, and gets the Make It or Break It feature on Digiwaxx Radio.</li>\n"
            "<li><strong>Elite, $199:</strong> everything in Starter, plus an Instagram story, a spot on the New Music "
            "Wednesdays DJ Call, a Performance Snapshot Report and an artist write-up on Digiwaxx.com.</li>\n</ul>",
            "<p>Both are one payment for one record. Nobody can promise which DJs will play it, and we don't sell "
            "<a href=\"/answers/is-spotify-playlist-promotion-worth-it\">playlist placement</a>.</p>"]),
    ],
    "faq": [
        ("Should I promote every song on my album?",
         "No. Choose one or two songs and put the whole push behind them. If the first one does well, send a second "
         "song six to eight weeks later."),
        ("Can I promote a song that is already out?",
         "Yes. DJs add records that are weeks or months old when the song works for their crowd. Send it with a clean "
         "version and tell people where it is already getting plays."),
        ("What if I don't have a clean version?",
         "Get one made before you submit. Radio and mixshow DJs can't play explicit lyrics on air, so a record without "
         "a clean version loses most of them."),
        ("How much does it cost to promote a song with Digiwaxx?",
         "Starter is $175 and Elite is $199. Each is a one time payment with no contract."),
    ],
    "related": ["campaigns/60-day-release-plan", "guides/how-to-release-a-single",
                "guides/song-rollout-timeline", "tools/release-day-checklist"],
}


def check():
    errors = []
    t, d = plain(PAGE["title"]), plain(PAGE["desc"])
    if len(t) > TITLE_MAX:
        errors.append(f"title {len(t)} chars")
    if not DESC_MIN <= len(d) <= DESC_MAX:
        errors.append(f"description {len(d)} chars")
    for r in PAGE["related"]:
        if not os.path.exists(f"{ROOT}/{r}.html"):
            errors.append(f"related page missing: {r}")
    if re.search("[\u2013\u2014]", json.dumps(PAGE, ensure_ascii=False)):
        errors.append("dash used as punctuation")
    return errors


def repoint(s):
    slugs = "|".join(OLD)
    # Footer column: three links to what is now one page.
    s = re.sub(r'[ \t]*<a href="/promote/promote-my-(?:album|ep|mixtape)">Promote My [^<]*</a>\r?\n', "", s)
    s = re.sub(rf'(<a href=")/promote/(?:{slugs})(">)Promote My Single(</a>)', rf"\g<1>{URL}\g<2>Promote My Music\g<3>", s)
    # Cards: one card per section, with the new page's name.
    s = re.sub(rf'(<a class="related-card" href=")/promote/(?:{slugs})("><span class="related-cat">[^<]*</span>'
               rf'<span class="related-t">)[^<]*', rf"\g<1>{URL}\g<2>{PAGE['h1']}", s)

    def one_card(m):
        seen = []

        def keep(c):
            if c.group(1) == URL and seen:
                return ""
            seen.append(1) if c.group(1) == URL else None
            return c.group(0)
        return re.sub(r'[ \t]*<a class="related-card" href="([^"]+)">.*?</a>\r?\n', keep, m.group(0))
    s = re.sub(r'(?s)<(div|section)[^>]*class="[^"]*grid[^"]*"[^>]*>.*?</\1>', one_card, s)
    # Anything left is a link in a sentence: send it to the matching section.
    return re.sub(rf"({re.escape(SITE)})?/promote/({slugs})(?![a-z0-9-])",
                  lambda m: (m.group(1) or "") + URL + ("" if m.group(1) else f"#{OLD[m.group(2)]}"), s)


def main():
    apply = "--apply" in sys.argv
    errors = check()
    if errors:
        raise SystemExit("\n".join(errors))
    path = f"{ROOT}{URL}.html"
    new = render(PAGE, URL, ("Promote", "/promote"))
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    wrote = lib.prose(old) != lib.prose(new)
    if wrote and apply:
        open(path, "w", encoding="utf-8").write(new)

    gone = [f for f in (f"{ROOT}/promote/{s}.html" for s in OLD) if os.path.exists(f)]
    if apply:
        for f in gone:
            os.remove(f)

    links = 0
    for f in sorted(glob.glob(f"{ROOT}/*.html") + glob.glob(f"{ROOT}/*/*.html")):
        s = open(f, encoding="utf-8").read()
        n = repoint(s)
        if n != s:
            links += 1
            if apply:
                open(f, "w", encoding="utf-8").write(n)

    vj = f"{ROOT}/vercel.json"
    cfg = json.load(open(vj, encoding="utf-8"))
    cfg["redirects"] = [r for r in cfg["redirects"] if r["source"].rsplit("/", 1)[-1] not in OLD] + [
        {"source": f"/promote/{s}", "destination": URL, "permanent": True} for s in OLD]
    if apply:
        open(vj, "w", encoding="utf-8").write(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
    print(f"{'APPLIED' if apply else 'DRY RUN'}: page {'written' if wrote else 'unchanged'}, "
          f"{len(gone)} retired, links repointed in {links} files")


if __name__ == "__main__":
    main()
