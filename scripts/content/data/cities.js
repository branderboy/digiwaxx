// City and regional pages moved to scripts/seo/city_content.py on 2026-12-19.
// The template that lived here (and combos.js, genre by city) produced 45 pages
// Google crawled and would not index. These stubs only let related links in the
// other data files resolve. generate.js never writes them.
const PAGES = [
  ['new-york', 'New York'], ['atlanta', 'Atlanta'], ['houston', 'Houston'], ['chicago', 'Chicago'],
  ['miami', 'Miami'], ['los-angeles', 'Los Angeles'], ['oakland', 'Oakland and the Bay Area'],
  ['washington-dc', 'Washington DC and the DMV'],
  ['northeast', 'Philadelphia, Baltimore and the Northeast'],
  ['south', 'Dallas, Memphis, New Orleans and the South'],
  ['midwest', 'Detroit and the Midwest'],
].map(([key, name]) => ({
  slug: `music-promotion-${key}`,
  category: 'promotion',
  title: `Music Promotion in ${name}`,
  navLabel: `Music Promotion ${name}`,
}));

module.exports = { PAGES };
