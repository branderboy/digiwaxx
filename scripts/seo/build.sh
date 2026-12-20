#!/usr/bin/env bash
# Rebuild every generated SEO artifact, in dependency order, then audit.
#
#   ./scripts/seo/build.sh           # dry run, changes nothing
#   ./scripts/seo/build.sh --apply   # write changes
#
# build_release_page writes the one page for singles, EPs, albums and mixtapes.
# build_city_pages writes the city and regional pages and retires old ones.
# meta_records and build_question_pages write the hand-written records and
# the November 2026 question pages first, so fix_meta never trims them.
# Order matters: the hubs and llms.txt read page titles, so metadata is fixed
# first; the mesh and sitemap read the hubs, so those come after. Every step is
# idempotent, so running this twice in a row is a no-op the second time.
set -euo pipefail
cd "$(dirname "$0")"
ARG="${1:-}"

for step in build_release_page build_city_pages meta_records build_question_pages sync_chrome fix_meta build_hubs rewire_links build_mesh enrich_schema build_llms build_sitemap; do
  echo "=== $step ==="
  python3 "$step.py" ${ARG:+"$ARG"}
done

# The audit exits non-zero when it finds problems; the utility pages (/404,
# /admin, /submit) are permanent expected orphans, so don't fail the build on it.
echo "=== audit ==="
python3 audit_links.py || true
