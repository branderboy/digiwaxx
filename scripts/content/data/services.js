// Money pages (release campaigns + outcome head terms) and audience pages.
// These are conversion pages: outcome first, the actual offer, then proof.
const OFFER = `<ul>
<li><strong>Record pool placement</strong> — your record serviced to the Digiwaxx network of 30,000+ club, mixshow, and radio DJs (every tier)</li>
<li><strong>Digiwaxx Radio &ldquo;Make It or Break It&rdquo; feature</strong> — the record goes up for a verdict on air (every tier)</li>
<li><strong>Elite adds:</strong> an IG story post on Digiwaxx, your song featured as a Make It or Break It on the NEW MUSIC WEDNESDAYS DJ Call, a Performance Snapshot Report, plus official Digiwaxx.com artist coverage &amp; write-up — SEO-indexed, still working after the campaign</li>
</ul>`;

// Single, EP, album and mixtape live on one page, /promote/promote-my-music,
// written by scripts/seo/build_release_page.py.
const headTerm = (p) => ({
  slug: p.slug,
  category: 'services',
  featured: p.featured,
  title: p.title,
  navLabel: p.navLabel,
  metaTitle: p.metaTitle,
  description: p.description,
  question: p.question,
  quickAnswer: p.quickAnswer,
  longAnswer: p.intro,
  sections: p.sections,
  faq: p.faq,
  related: p.related,
  cta: p.cta || { kicker: 'Ready?', headline: 'Submit your record to Digiwaxx.', sub: 'Starter $175 · Elite $199 — one-time payment, no contracts, live since 1998.', button: 'Promote My Record' },
});

const HEAD_TERMS = [
  {
    slug: 'music-promotion-service', featured: true,
    title: 'Music Promotion Service',
    navLabel: 'Music Promotion Service',
    metaTitle: 'Music Promotion Service: DJs & Radio Since 1998 | Digiwaxx',
    description: 'A music promotion service built on access: 30,000+ DJs, Digiwaxx Radio features, and published artist coverage. One-time payment, no contracts.',
    question: 'What does a real music promotion service actually do?',
    quickAnswer: 'A real music promotion service delivers access, not ads: your record placed with working DJs and put up for a verdict on Digiwaxx Radio, with published coverage on the top tier — channels you cannot reach alone. Digiwaxx has been that access point since 1998, with a network of 30,000+ DJs.',
    intro: 'Most things sold as "music promotion" are one of three cheap substitutes: ad management you could run yourself, botted numbers that poison your data, or spam blasts nobody opens. The test of a real service is simple — does it put your record in front of audiences you could not reach on your own? That is what a record pool with 27 years of DJ relationships does structurally.',
    sections: [
      { h2: 'What Your Campaign Includes', html: OFFER },
      {
        h2: 'How to Judge Any Promotion Service (Including Us)',
        html: `<ul>
<li><strong>Access you can verify:</strong> a real network with a real history — Digiwaxx has serviced DJs since 1998</li>
<li><strong>No fake guarantees:</strong> nobody honest promises specific spins or streams; DJs and audiences decide. Honest services guarantee delivery and reach, not reactions</li>
<li><strong>Real deliverables:</strong> placements, features, and reports you can see — not a dashboard of unverifiable "impressions"</li>
<li><strong>Clean methods:</strong> anything involving bots or bought streams can get your music removed from DSPs — walk away</li>
</ul>`,
      },
    ],
    faq: [
      { q: 'How much does the service cost?', a: 'Two one-time packages: Starter $175 and Elite $199. No subscriptions, no contracts — one campaign per record.' },
      { q: 'What do I need to get started?', a: 'A finished, mastered record — ideally with clean, dirty, and instrumental versions — plus artwork and your basic info. Submit and the campaign starts from there.' },
      { q: 'Do you work with unsigned artists?', a: 'Yes — most Digiwaxx campaigns are for independent artists. The network judges records, not rosters.' },
    ],
    related: ['independent-music-promotion', 'how-much-does-music-promotion-cost', 'what-happens-after-you-submit-music'],
  },
  {
    slug: 'independent-music-promotion', featured: true,
    title: 'Independent Music Promotion',
    navLabel: 'Independent Music Promotion',
    metaTitle: 'Independent Music Promotion: Label Infrastructure, No Label | Digiwaxx',
    description: 'Independent music promotion that rents you the label machine: DJ servicing to 30,000+ DJs, Digiwaxx Radio, and published coverage — while you keep 100% of everything.',
    question: 'How does music promotion work for independent artists?',
    quickAnswer: 'Independent promotion means renting the infrastructure labels own — DJ servicing, radio pushes, playlist placement, press — campaign by campaign, while keeping your masters, your royalties, and your decisions. The DJ network is the piece you can access on day one.',
    intro: 'The independent advantage is real: you keep everything. The independent disadvantage is also real: labels have standing machinery — DJ servicing pipelines, radio relationships, press contacts — that took decades to build. The modern answer isn’t signing; it’s renting exactly the machinery you need, per release. That is what Digiwaxx has been for independent artists since 1998.',
    sections: [
      { h2: 'What You Get Per Campaign', html: OFFER },
      {
        h2: 'The Independent Playbook',
        html: `<ol>
<li><strong>Own your foundation:</strong> masters, splits in writing, PRO registration, consistent profiles</li>
<li><strong>Rent amplification per release:</strong> DJ service and coverage when a record is ready — no contracts, no points on your masters</li>
<li><strong>Keep the assets:</strong> every campaign leaves you with DJ relationships, spin history, and data — and on Elite, published coverage — things a label would own for you</li>
<li><strong>Compound:</strong> release every 4–8 weeks into an increasingly warm network</li>
</ol>`,
      },
    ],
    faq: [
      { q: 'Can independent artists really compete with label acts?', a: 'In the DJ channel, yes — DJs judge records, not rosters. A properly serviced independent record sits in the same crate as major releases and wins the same way: by moving rooms.' },
      { q: 'What should an independent artist spend on promotion?', a: 'A defensible starting range is $200–$500 per release across packaging, DJ service, and content — see the Release Budget Calculator for your split. Scale spend as data proves what works.' },
    ],
    related: ['music-promotion-service', 'music-promotion-for-beginners', 'can-independent-artists-use-digiwaxx', 'release-budget-calculator'],
  },
];

// Audience pages — who the service is for and how each uses it.
const audience = (a) => ({
  slug: `music-promotion-for-${a.slug}`,
  category: 'services',
  title: `Music Promotion for ${a.name}`,
  navLabel: `For ${a.name}`,
  metaTitle: `Music Promotion for ${a.name} | Digiwaxx`,
  description: a.description,
  question: `How do ${a.name.toLowerCase()} use Digiwaxx?`,
  quickAnswer: a.quickAnswer,
  longAnswer: a.intro,
  sections: a.sections,
  faq: a.faq,
  related: a.related,
});

const AUDIENCES = [
  {
    slug: 'record-labels', name: 'Record Labels',
    description: 'How indie labels use Digiwaxx: DJ servicing for the whole roster, per-release campaigns without per-release infrastructure, and reaction data for A&R decisions.',
    quickAnswer: 'Labels use Digiwaxx as their DJ-servicing department: every priority release goes to 30,000+ DJs through one pipeline, with feedback and spin activity flowing back as A&R-grade data — no in-house radio/club promo staff required.',
    intro: 'Every label knows the math: in-house DJ and radio promotion staff is a six-figure fixed cost, and most indie labels can’t carry it. The pool model turns that fixed cost into a per-release line item — the same servicing majors buy, purchased campaign by campaign.',
    sections: [
      {
        h2: 'How Labels Run It',
        html: `<ul>
<li><strong>Priority servicing:</strong> each focus release packaged and serviced to the full network on schedule</li>
<li><strong>Reaction data as A&R:</strong> which records DJs pull, in which cities, in which formats — before you commit marketing spend</li>
<li><strong>Roster coverage:</strong> Elite write-ups on Digiwaxx.com build each act's search footprint under your label's story</li>
<li><strong>No lock-in:</strong> per-record campaigns mean you scale servicing up and down with your release calendar</li>
</ul>`,
      },
      {
        h2: 'The Data Angle',
        html: `<p>The most underused label asset in the pool relationship is the feedback loop. DJ downloads and spins by market tell you where each record over-indexes — which is where your next video budget, radio push, and routing should go. Labels that read pool data spend their promotion budgets where reaction already exists.</p>`,
      },
    ],
    faq: [
      { q: 'Can we service multiple releases?', a: 'Yes — each release runs as its own campaign, so a label can put its whole front-line schedule through the network and prioritize by tier.' },
      { q: 'Do you work with distribution partners?', a: 'Pool servicing is independent of your distribution — it complements whatever DSP delivery you already have. Submit the DJ-ready files and the campaign runs alongside your release plan.' },
    ],
    related: ['music-promotion-service', 'how-record-pools-work', 'what-happens-after-you-submit-music'],
  },
  {
    slug: 'managers', name: 'Managers',
    description: 'How artist managers use Digiwaxx: a repeatable promotion system per release, proof kits for pitching, and DJ data that guides booking and routing.',
    quickAnswer: 'Managers use Digiwaxx as the repeatable promotion layer in every release plan: one submission covers DJ servicing and Digiwaxx Radio, with coverage on Elite — and the reaction data becomes the manager’s ammunition for bookings, radio pitches, and label conversations.',
    intro: 'A manager’s job is leverage: turning an artist’s work into opportunities. Every opportunity conversation — promoters, programmers, editors, labels — starts with the same question: what’s moving? The pool campaign is how a manager manufactures the answer.',
    sections: [
      {
        h2: 'The Manager’s Workflow',
        html: `<ul>
<li><strong>Slot the campaign into every rollout:</strong> service 1–2 weeks pre-release, same calendar every time (see the <a href="/campaigns/60-day-release-plan">60-Day Release Plan</a>)</li>
<li><strong>Build the proof kit:</strong> DJ activity and spins — plus, on Elite, the Performance Snapshot Report and published coverage — become the one-sheet for every pitch</li>
<li><strong>Route off the data:</strong> book the cities where DJs are reacting — rooms where the record already works are rooms that convert</li>
<li><strong>Protect the artist:</strong> one-time campaign pricing, no contracts, nothing touching masters or royalties</li>
</ul>`,
      },
    ],
    faq: [
      { q: 'Can I manage campaigns for multiple artists?', a: 'Yes — each record is its own submission and campaign, so a manager can run their whole roster through the same system and calendar.' },
      { q: 'What makes the campaign useful beyond the spins?', a: 'The receipts. DJ feedback and spin activity — and on Elite, the Performance Snapshot Report and published coverage — are third-party proof, the difference between a manager saying "trust me" and showing a moving record.' },
    ],
    related: ['music-promotion-for-record-labels', 'get-booked-for-shows', '60-day-release-plan', 'im-getting-traction'],
  },
  {
    slug: 'producers', name: 'Producers',
    description: 'How producers use Digiwaxx: break records you produced, put instrumentals in DJ crates, and build the producer name DJs and artists recognize.',
    quickAnswer: 'Producers use Digiwaxx two ways: campaign the records you produced (your name in the credits travels with every spin), and get instrumentals into DJ crates — where they feed freestyles, edits, and the rooms where producer reputations are made.',
    intro: 'Producers live one layer behind the artist, but DJ culture has always known the names on the beat — and a producer whose records work in rooms gets the next placement, the next tag shouted, the next artist calling. The pool is the producer’s distribution channel for reputation.',
    sections: [
      {
        h2: 'The Producer Plays',
        html: `<ul>
<li><strong>Campaign your placements:</strong> when a record you produced gets serviced, your credit rides 30,000+ crates — make sure metadata carries your name</li>
<li><strong>Instrumentals are currency:</strong> DJs use them for blends, edits, and freestyle sessions; every use is your sound in a room</li>
<li><strong>Producer-artist joint campaigns:</strong> split a campaign with the artist you produced — same record, both names build</li>
<li><strong>The Elite coverage layer:</strong> an SEO-indexed write-up about the record includes the story of who made it</li>
</ul>`,
      },
    ],
    faq: [
      { q: 'Can I submit a record I produced but don’t perform on?', a: 'Submit with the artist’s agreement — the campaign promotes the record, and correct credits make sure the production name travels with it.' },
      { q: 'Do DJs actually read producer credits?', a: 'The good ones, obsessively — knowing who is producing heat is part of the job. Correct metadata is how your name compounds across records.' },
    ],
    related: ['how-club-djs-discover-new-songs', 'i-made-a-song'],
  },
  {
    slug: 'djs', name: 'DJs',
    description: 'What Digiwaxx offers DJs: a curated feed of new, DJ-ready records since 1998 — and how DJs in the network shape which records break.',
    quickAnswer: 'For DJs, Digiwaxx is the supply line: a curated feed of new records in DJ-ready form — clean, dirty, instrumental, correctly tagged — from labels and serious independents, plus the platform where your feedback helps decide what breaks next.',
    intro: 'Digiwaxx has been a DJ-side service since 1998 — the pool exists because working DJs need a steady, trusted source of playable records, and the artist side exists because that DJ network is real. If you play out — clubs, radio, mixshows, mobile — this is the room where new records reach you first.',
    sections: [
      {
        h2: 'What DJs Get',
        html: `<ul>
<li><strong>DJ-ready files:</strong> clean/dirty/instrumental versions, correct metadata and BPM — records you can drop into tonight's set</li>
<li><strong>First access:</strong> records serviced to the pool often land before public release</li>
<li><strong>A voice in what breaks:</strong> your downloads and feedback are the reaction data that moves records up the chain</li>
<li><strong>The network effect:</strong> 30,000+ working peers — the crates you check are the crates everyone checks</li>
</ul>`,
      },
    ],
    faq: [
      { q: 'How do I join the Digiwaxx DJ network?', a: 'Reach out through the site — pool membership is for working DJs, and verification is what keeps the network valuable on both sides.' },
      { q: 'What does Digiwaxx expect from member DJs?', a: 'What pools have always run on: play what works for your rooms and let the feedback flow — honest reaction data is the product.' },
    ],
    related: ['how-record-pools-work', 'how-do-djs-find-new-music', 'what-is-a-record-pool', 'does-dj-promotion-still-work'],
  },
];

module.exports = [
  ...HEAD_TERMS.map(headTerm),
  ...AUDIENCES.map(audience),
];
