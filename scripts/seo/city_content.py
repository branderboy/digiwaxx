#!/usr/bin/env python3
"""Hand-written copy for the city and regional pages.

Search Console (Aug 24 to Dec 18 2026) showed 45 city and genre-in-city pages
built from one template. Google had crawled nearly all of them and indexed
almost none. These 11 pages replace them. Each one has its own argument, its
own sections and its own questions, and takes in the genre pages that used to
sit beside it as an in-page section (the id is the anchor old links point at).

Rules for anyone editing this file:
  - say what a record needs in that market, not that the market matters
  - no results, quotes, partner names or play counts unless we can show them
  - Digiwaxx services one national network. Never write that a campaign is
    sent to one city only. The city work is what the artist does with it.
  - no dashes as punctuation
"""

# city key -> page. "sections" are (anchor id or None, heading, [html blocks]).
PAGES = {
    "new-york": {
        "h1": "Music Promotion in New York",
        # Title and description are owned by meta_records.py. Keep both in step.
        "title": "Music Promotion in New York: Get Your Song to NYC DJs",
        "desc": "Promote your music in New York the way records break there: get it into the "
                "crates of working NYC club, mixshow and mobile DJs, then build on the reaction.",
        "question": "How do I get my song played by DJs in New York?",
        "answer": "Pick the part of New York your record belongs to, get a clean, dirty and instrumental "
                  "version to the DJs who play that sound, and spend the next month following up where it "
                  "gets played. A drill record, an Afrobeats record and a dancehall record can all work in "
                  "New York in the same week without ever sharing a DJ.",
        "intro": "Most artists promoting here already have the song out. They have posted it, sent it to a few DJs "
                 "on Instagram and heard nothing back. That is usually a sorting problem. New York is several "
                 "music markets sharing one subway map, and a message that treats it as a single city lands "
                 "with people who were never going to play the record.",
        "sections": [
            (None, "Start with the borough, then the DJ", [
                "<p>Central Brooklyn is where Caribbean and drill audiences overlap. The Bronx has hip hop's "
                "founding story and its own drill scene. Upper Manhattan and the Bronx carry Dominican "
                "audiences. Queens covers more languages than most states. Manhattan clubs draw the mixed, open "
                "format crowd, which makes them the hardest rooms to enter with an unknown record.</p>",
                "<p>Write down the one neighborhood where a stranger is most likely to like your song. Go and "
                "hear who plays there on a Friday. Those names are worth more to you than a list of the most "
                "famous DJs in the city.</p>",
            ]),
            ("hip-hop", "Hip hop in New York", [
                "<p>New York listeners give a new rapper very little time, and so do the DJs. Get to the first "
                "verse quickly. Send a version with a short DJ intro so the record can be mixed in without "
                "talking over your opening line. Include the instrumental too, because freestyles over it are "
                "free exposure for the beat and the title.</p>",
            ]),
            ("drill", "Drill in Brooklyn and the Bronx", [
                "<p>Drill travels through parties, dance clips and reaction videos before it reaches a club set. "
                "The thing that stops most drill records going further is the missing clean version. A mixshow "
                "can't air the explicit file and plenty of venues won't book around it. Cut a real clean edit "
                "that keeps the bounce, and not a track full of silent gaps.</p>",
            ]),
            ("afrobeats", "Afrobeats in New York", [
                "<p>The African party circuit runs through student associations, promoter nights and the rooms "
                "shared with Caribbean crowds. DJs on that circuit blend Afrobeats, amapiano and dancehall in a "
                "single set, so label the tempo correctly and send the instrumental. If you are releasing from "
                "Lagos or Accra, follow the "
                "<a href=\"/guides/lagos-accra-to-new-york-dj-promotion-plan\">week by week plan for reaching "
                "New York</a>.</p>",
            ]),
            ("reggae", "Reggae and dancehall in New York", [
                "<p>Brooklyn's Caribbean community gives dancehall and soca a year round audience, and the weeks "
                "before the Labor Day parade are the busiest of all. Service a summer record by June. Selectors "
                "want the riddim name, a clean juggling edit and an instrumental they can voice a dub over.</p>",
            ]),
            (None, "What radio in New York will and won't do for you", [
                "<p>Hot 97, Power 105.1 and WBLS are the stations most artists name. Daytime rotation on "
                "stations that size is decided well above the DJ, and a new independent record rarely starts "
                "there. Mixshows are different. The DJ has more say over what goes in, and that is the slot to "
                "aim for once you can show the record working in clubs. Our guide to "
                "<a href=\"/guides/mixshow-vs-rotation\">mixshow and rotation</a> explains the gap between them.</p>",
                "<p>Nobody can honestly sell you a guaranteed spin on a New York station. We don't either.</p>",
            ]),
            (None, "Where Digiwaxx fits", [
                "<p>The record pool started in New York in the 1970s, when club DJs organized so labels could "
                "send music to one place. Digiwaxx came out of that same city in 1998 and now services 30,000+ "
                "DJs across the country. Your record goes to the whole network, filed by genre, and New York DJs "
                "are part of it.</p>",
                "<p>That gets the file in front of people you could not reach one at a time. It doesn't replace "
                "showing up. The artists who get the most out of a campaign here use the first month to visit "
                "the rooms where the song is being played.</p>",
            ]),
            (None, "A four week plan for a New York release", [
                "<ol>\n"
                "<li><strong>Before you submit.</strong> Finish the clean, dirty and instrumental versions. Put "
                "your contact details in the file tags.</li>\n"
                "<li><strong>Week one.</strong> The record is reviewed and goes out to the network. Post the "
                "song yourself the same week so a DJ who looks you up finds something current.</li>\n"
                "<li><strong>Weeks two and three.</strong> Check the New York figures in Shazam and Spotify for "
                "Artists. Thank every DJ who plays it and ask which version they used.</li>\n"
                "<li><strong>Week four.</strong> Take the proof you have to mixshows and promoters in the "
                "borough that responded. If nothing responded, change the edit or the lane before you spend "
                "more.</li>\n</ol>",
                "<p>The <a href=\"/answers/what-happens-after-you-submit-music\">full timeline after you "
                "submit</a> covers each stage in more detail.</p>",
            ]),
        ],
        "faq": [
            ("Do I need to live in New York to get played there?",
             "No. DJs choose the file, not the address. Living elsewhere does make follow up harder, so plan at "
             "least one visit to the part of the city that responds."),
            ("How much does it cost to send a song to New York DJs?",
             "A Digiwaxx campaign is a one time payment. Starter is $175 and Elite is $199. Both service the "
             "record to the full DJ network, which includes New York."),
            ("Can you send my record only to New York DJs?",
             "Campaigns go to the national network, so your song is not limited to one city. You then put your "
             "own time into New York once you can see who picked it up."),
            ("What if my record is explicit?",
             "Send it along with a clean version. DJs can use the explicit file in a club. Radio mixshows, "
             "college events and day parties need the clean one."),
        ],
        "related": ["guides/how-to-get-djs-to-play-my-song", "promote/promote-my-single",
                    "guides/how-to-get-radio-play", "answers/what-is-a-record-pool"],
    },
    "atlanta": {
        "h1": "Music Promotion in Atlanta",
        "title": "Music Promotion in Atlanta: Let the Clubs Hear It First",
        "desc": "Atlanta DJs hear new records every night, so yours has to work on a club system first. See "
                "what to send, which rooms fit your sound and how to follow up.",
        "question": "How do I get Atlanta DJs to play my record?",
        "answer": "Make sure the record holds up on a loud system, send a clean, dirty and instrumental version, and "
                  "aim for the clubs before the radio. In Atlanta the club play is the evidence that everyone "
                  "else in the business asks about.",
        "intro": "Atlanta has been the center of Southern rap for decades, which means its DJs are offered more new "
                 "music than almost anyone. Being local doesn't make you stand out here. A record that a DJ can "
                 "drop at midnight without losing the floor does.",
        "sections": [
            (None, "Test the mix before you test the market", [
                "<p>Strip clubs and big room parties have long been where Atlanta records get their first real "
                "hearing. Both use heavy low end. Play your master on a club system, or at least in a car with "
                "a subwoofer, next to two records that are working now. If yours sounds smaller, fix it before "
                "any DJ hears it. They will not listen twice.</p>",
            ]),
            ("hip-hop", "Hip hop in Atlanta", [
                "<p>Lead with the hook. DJs here often bring a new record in for one verse and one chorus to see "
                "what the room does, so a long intro costs you the test. A version that opens on the hook gives "
                "them an easy way to try it.</p>",
            ]),
            ("rnb", "R&amp;B in Atlanta", [
                "<p>R&amp;B lives earlier in the night and on weekend afternoons, at lounges, day parties and "
                "grown crowds that came to sing along. The DJs who play those rooms keep a song for months when "
                "it works. Send the exact tempo and a clean version, because much of that programming happens "
                "before ten.</p>",
            ]),
            ("afrobeats", "Afrobeats in Atlanta", [
                "<p>Atlanta's African community and its college campuses support regular Afrobeats and amapiano "
                "nights. Those DJs also play hip hop crowds, which makes the city useful for a record that "
                "wants to cross over. A remix or verse that gives a rap DJ a reason to play it can help.</p>",
            ]),
            ("gospel", "Gospel in Atlanta", [
                "<p>Gospel moves through churches, choirs, announcers and Sunday programming. The relationship "
                "matters more than the blast. Send a one page story about the song and the artist with the "
                "file, and expect to follow up over months. The <a href=\"/promotion/gospel-promotion\">gospel "
                "promotion guide</a> covers that circuit.</p>",
            ]),
            (None, "Use Atlanta to reach the rest of the South", [
                "<p>DJs and promoters move constantly between Atlanta, the Carolinas, Alabama, Tennessee and "
                "Florida. When a DJ in Atlanta reacts, ask where else they play that month. A second city that "
                "comes through a DJ who already likes the record is far easier than a cold start. Our page on "
                "<a href=\"/promotion/music-promotion-south\">promoting in the South</a> picks up from there.</p>",
            ]),
        ],
        "faq": [
            ("Should I pay a club DJ in Atlanta directly to play my song?",
             "Ask what you are paying for. Paying to host a night or appear at one is ordinary business. Paying "
             "for a single spin tells you nothing about whether the crowd likes the record."),
            ("Is Atlanta a good first market for an unknown artist?",
             "It is a hard one. If you have a hometown where people already know you, prove the record there "
             "and bring that evidence to Atlanta."),
        ],
        "related": ["campaigns/club-record-campaign", "guides/how-to-promote-a-rap-song",
                    "goals/get-club-plays", "promote/promote-my-single"],
    },
    "houston": {
        "h1": "Music Promotion in Houston",
        "title": "Houston Music Promotion: Get Your Record Into Texas Sets",
        "desc": "Houston backs its own artists and keeps records in play for a long time. See which versions "
                "Texas DJs ask for and where rap, R&amp;B, Afrobeats and Latin fit.",
        "question": "How do I promote my music in Houston?",
        "answer": "Give Houston DJs a version made for how the city listens. That means a clean and dirty master, an "
                  "instrumental and, if the record suits it, a slowed and chopped version. Then work the car "
                  "scene and the clubs together, because in Houston one feeds the other.",
        "intro": "Houston built a rap business without waiting for New York or Los Angeles, through independent "
                 "tapes and DJs who sold directly to listeners. That habit survives. People here will support an "
                 "artist they found through a local DJ long before a national outlet mentions the name.",
        "sections": [
            (None, "The slowed version is worth making", [
                "<p>Chopped and screwed started here with DJ Screw, and slowed versions still get played. Ask a "
                "Houston DJ to do the chop. You get a version that sounds right and a DJ with a reason to play "
                "it, which a pitch filter on your own laptop will not give you.</p>",
            ]),
            ("hip-hop", "Hip hop in Houston", [
                "<p>Records get lived with in cars as much as clubs, so length and replay matter. A song that "
                "takes a minute to settle in can still work in Houston when it would lose a room in Atlanta. "
                "Car meets and slab gatherings are a real place to hand a DJ your music.</p>",
            ]),
            ("rnb", "R&amp;B in Houston", [
                "<p>Houston has a deep adult R&amp;B audience built around lounges, brunches, line dance nights "
                "and Southern soul parties. If your song has a line dance in it, film the steps clearly from "
                "the front and send the clip with the file.</p>",
            ]),
            ("afrobeats", "Afrobeats in Houston", [
                "<p>Houston is home to one of the largest Nigerian communities in the United States, with "
                "weddings, birthdays and concerts that keep DJs working every weekend. Private events matter as "
                "much as clubs. A wedding DJ who likes your record may play it to three hundred people who all "
                "know each other. Read <a href=\"/africa/nigeria-us-dj-promotion\">how Nigerian artists reach "
                "U.S. DJs</a> for the wider route.</p>",
            ]),
            ("latin", "Latin music in Houston", [
                "<p>Regional Mexican and urbano have separate DJs, venues and radio here. Tag the record with "
                "the right style before you send it. A corrido filed as reggaeton goes to people who can't use "
                "it. Artists releasing from Mexico can start with the "
                "<a href=\"/mx/promocion-musica-mexicana-eeuu\">Spanish language guide</a>.</p>",
            ]),
            (None, "Next stop after Houston", [
                "<p>Dallas, Austin and San Antonio are each a few hours by road, and DJs travel between them. If "
                "Houston responds, book the other three within the same month while the clips are still recent. "
                "See <a href=\"/promotion/music-promotion-south\">Dallas and the wider South</a>.</p>",
            ]),
        ],
        "faq": [
            ("Do I need a chopped and screwed version of my song?",
             "It helps with hip hop and R&amp;B aimed at Texas. It does nothing for gospel, Afrobeats or most "
             "Latin records, so skip it there."),
            ("How long does a record last in Houston?",
             "There is no fixed answer, but plan for a longer run than you would in a trend driven market. Keep "
             "serving content for the same song for two or three months before you move on."),
        ],
        "related": ["guides/how-to-promote-a-rap-song", "guides/how-songs-break-city-by-city",
                    "promote/promote-my-mixtape", "goals/get-booked-for-shows"],
    },
    "chicago": {
        "h1": "Music Promotion in Chicago",
        "title": "Chicago Music Promotion: Drill, House or Steppers DJs?",
        "desc": "Chicago DJs specialize, so a drill, house or steppers record each needs a different crate. "
                "Find out which one is yours, what to send and how to follow up.",
        "question": "Which Chicago DJs should get my record?",
        "answer": "The ones who already play your exact style. Chicago has separate circuits for drill and hip hop, "
                  "house, steppers R&amp;B and gospel. Few DJs cross between them, so the right label on the "
                  "record matters more here than in most cities.",
        "intro": "Chicago gave the world house music and drill, and it still treats them as separate trades. An "
                 "artist who sends the same message to every Chicago DJ ends up in front of a house veteran with "
                 "a drill record. Decide which room the song belongs in and most of the work gets simpler.",
        "sections": [
            ("hip-hop", "Hip hop in Chicago", [
                "<p>The South and West Sides have their own party DJs, and downtown clubs play a broader mix. "
                "Dance matters too. Footwork and older juke records taught Chicago crowds to judge a beat by "
                "what their feet can do with it, so an uptempo edit can open rooms that the original can't.</p>",
            ]),
            ("drill", "Drill in Chicago", [
                "<p>Chicago drill began with teenagers uploading videos, and the video is still how many people "
                "meet the song. Have one ready when the record goes out, even a simple one. Venues and radio "
                "are cautious with the genre. A clean version and lyrics that a promoter can stand behind "
                "will decide how far the record gets.</p>",
            ]),
            ("rnb", "R&amp;B and steppers in Chicago", [
                "<p>Stepping is a dance with its own events, teachers and DJs, and those DJs need a smooth "
                "groove at a steady tempo that couples can step to. If your song is close, commission a "
                "steppers mix. Plenty of R&amp;B records have had a second life that way, long after the "
                "original release week ended.</p>",
            ]),
            ("gospel", "Gospel in Chicago", [
                "<p>Modern gospel grew up in Chicago churches, and the city still has choirs, announcers and "
                "programs that take new songs seriously. Send the clean master, the songwriter credits and the "
                "scripture or story behind the song. Ask which Sunday program it suits before you ask for "
                "a play.</p>",
            ]),
            (None, "House records need a different file", [
                "<p>House DJs mix long. Give them an extended version with at least sixteen bars of drums at "
                "each end. A three minute streaming edit forces the DJ to build that version, and most will "
                "reach for a record that arrived ready.</p>",
            ]),
        ],
        "faq": [
            ("Can one record work in more than one Chicago scene?",
             "Yes, if you make a version for each. An R&amp;B song can have a steppers mix and a house remix. "
             "Service them as clearly labeled versions so each DJ opens the right one."),
            ("Should I promote in Chicago or Detroit first?",
             "Follow the sound. House, steppers and drill point to Chicago. Fast independent rap with a Michigan "
             "feel points to <a href=\"/promotion/music-promotion-midwest\">Detroit</a>."),
        ],
        "related": ["guides/how-to-reach-djs", "guides/how-to-get-radio-play",
                    "goals/get-club-plays", "promote/promote-my-single"],
    },
    "miami": {
        "h1": "Music Promotion in Miami",
        "title": "Miami Music Promotion: One Record, Every Kind of Club DJ",
        "desc": "Miami DJs mix hip hop, reggaeton, dancehall and house in one night. See how to prepare a "
                "record for that set, when to release and what to send ahead.",
        "question": "How do I get my record into Miami clubs?",
        "answer": "Make it easy to mix with records from other genres. A Miami DJ may move from rap to reggaeton to "
                  "house within an hour, so a song with a clean intro, the correct tempo and a Spanish or "
                  "Caribbean connection has more places to go.",
        "intro": "Miami crowds include people from New York, Bogota, Kingston and London on the same night. That is "
                 "the attraction, and it is also the trap. A packed room of tourists can love your song and leave "
                 "no trace by Monday, so artists need a way to tell visitor excitement from a local following.",
        "sections": [
            (None, "Separate the beach from the city", [
                "<p>South Beach plays to visitors. Little Haiti, Miami Gardens, Wynwood, Hialeah and Broward "
                "County play to people who live there. The beach gives you clips. The neighborhoods give you "
                "fans who can come back next week. Put your own time into the second group.</p>",
            ]),
            ("latin", "Latin music in Miami", [
                "<p>Miami is where much of the U.S. Latin music business works, and its DJs treat reggaeton, "
                "dembow and salsa as everyday material. Bilingual records do well when both languages are in "
                "the chorus, not only in a guest verse. Send Spanish and English descriptions with the "
                "file. The <a href=\"/promotion/latin-music-promotion\">Latin promotion guide</a> explains how "
                "the lanes divide.</p>",
            ]),
            ("reggae", "Reggae and dancehall in Miami", [
                "<p>Jamaican, Haitian and Trinidadian communities across Miami-Dade and Broward support sound "
                "systems and selectors all year. Miami Carnival in October is the date to build toward with "
                "dancehall or soca. Have the record out by late August so selectors know it before the week "
                "arrives.</p>",
            ]),
            ("hip-hop", "Hip hop in Miami", [
                "<p>Miami bass left the city with a love of fast, physical records. Rap that sits near that "
                "tempo mixes easily beside dance and Caribbean music. A slower song needs a remix or it will "
                "only fit a short part of the night.</p>",
            ]),
            (None, "Be careful with Miami Music Week", [
                "<p>Every March the industry arrives and every DJ's inbox fills. An unknown record sent that "
                "week disappears. Service it in January or February and use the week itself to meet the DJs who "
                "have already heard it.</p>",
            ]),
        ],
        "faq": [
            ("Do I need a Spanish version of my song for Miami?",
             "You don't need one. A bilingual hook or a remix with a Latin artist gives DJs more places to play "
             "it, but a forced translation is easy to hear and rarely lasts."),
            ("Does a Miami club play help me overseas?",
             "It can. DJs from Latin America, the Caribbean and Europe work in the city. Ask for names when a "
             "visiting DJ plays the record and follow up while they still remember it."),
        ],
        "related": ["promotion/dancehall-promotion", "es/promocion-dj-estados-unidos",
                    "campaigns/club-record-campaign", "guides/how-to-build-anticipation"],
    },
    "los-angeles": {
        "h1": "Music Promotion in Los Angeles",
        "title": "Los Angeles Music Promotion: Reach DJs Before the A&amp;Rs",
        "desc": "In Los Angeles the person hearing your song may work at a label. See how to build DJ support "
                "in LA first, so there is something to show when they ask.",
        "question": "How do I promote my music in Los Angeles?",
        "answer": "Build a small, real following with DJs in one part of LA before you chase industry meetings. The "
                  "label people are there, and the first thing they check is whether anybody is already playing "
                  "or saving the record.",
        "intro": "Artists move to Los Angeles to be near the business and then spend a year at showcases where "
                 "everyone in the audience is also an artist. Working DJs are a better first audience. They need "
                 "new records every week and they can tell you by Sunday whether yours held the floor.",
        "sections": [
            (None, "LA is spread out, so choose an area", [
                "<p>Hollywood clubs, downtown warehouses, South LA functions, the San Gabriel Valley, Long Beach "
                "and the Inland Empire don't share a crowd. Driving between them takes an evening. Choose one "
                "or two areas where your audience lives and go to the same nights until the DJs know your "
                "face.</p>",
            ]),
            ("hip-hop", "Hip hop in Los Angeles", [
                "<p>The West Coast sound favors space, bass and a bounce people can dance to at a backyard party. "
                "Function DJs, the ones who play house parties and quinceaneras as well as clubs, give a "
                "record more plays in a month than one Hollywood residency. They are also much easier to "
                "reach.</p>",
            ]),
            (None, "Latin and dance records in LA", [
                "<p>Los Angeles has one of the country's biggest audiences for regional Mexican music and an "
                "equally serious dance scene. Both use their own DJs and venues. If that is your lane, label it "
                "plainly and send the mix friendly version first. An LA house DJ wants the extended cut, while a "
                "regional Mexican DJ wants the version the dance floor already knows.</p>",
            ]),
            (None, "Have the paperwork ready", [
                "<p>Music supervisors, publishers and managers are in those rooms too. If one asks about your "
                "song, they will want to know who owns the master, who wrote it and whether the samples are "
                "cleared. Settle the splits before you service the record. Our "
                "<a href=\"/tools/epk-builder\">free press kit builder</a> puts the basics on one page.</p>",
            ]),
        ],
        "faq": [
            ("Do I have to move to Los Angeles to promote there?",
             "No. Service the record from where you live and go when there is a reason to, such as a DJ who is "
             "already playing it or a show you can fill."),
            ("Is DJ promotion useful if I want sync placements?",
             "Indirectly. Supervisors choose songs that fit a scene, not songs with the most spins. DJ support "
             "helps them find you and shows the record connects with people."),
        ],
        "related": ["tools/epk-builder", "promote/music-promotion-for-managers",
                    "guides/how-to-reach-djs", "goals/get-more-fans"],
    },
    "oakland": {
        "h1": "Music Promotion in Oakland and the Bay Area",
        "title": "Bay Area Music Promotion: Oakland DJs, Functions and Clubs",
        "desc": "Bay Area records break at functions before they reach clubs. See how to get your song to "
                "Oakland DJs, what tempo travels and when to take it outside.",
        "question": "How do I get my song played in Oakland and the Bay Area?",
        "answer": "Start with function DJs, the ones working house parties, warehouse nights and car culture events. "
                  "In the Bay a song that moves a function gets requested in the clubs afterward. Keep the energy "
                  "up and the intro short.",
        "intro": "The Bay Area has always run its own music business, from artists selling tapes out of the trunk to "
                 "the hyphy years. It is loyal to that history. An artist from outside who arrives with a copy of "
                 "the local sound is spotted quickly, and an artist with their own record and some respect for "
                 "the place can do well.",
        "sections": [
            ("hip-hop", "Hip hop in the Bay Area", [
                "<p>Uptempo drums, room for call and response and a line people can shout. Those are the parts "
                "of a Bay record that DJs lean on. If your song is slow, offer a faster remix made by a Bay "
                "producer. It will sound more honest than your own attempt and brings that producer's audience "
                "with it.</p>",
            ]),
            (None, "Oakland, San Francisco, San Jose and Vallejo", [
                "<p>Oakland sets the tone for rap and dance. San Francisco has more clubs and a bigger "
                "electronic crowd. San Jose draws Latin and Asian audiences that promoters elsewhere overlook. "
                "Vallejo and Richmond have their own rap history. Treat them as four or five nights on one "
                "run, because each is under two hours from the others when traffic allows.</p>",
            ]),
            (None, "When to leave the Bay", [
                "<p>Some Bay records stay local because nobody takes them further. Once you can name several DJs "
                "playing the song, take it to Sacramento and then "
                "<a href=\"/promotion/music-promotion-los-angeles\">Los Angeles</a>. National servicing helps at "
                "this point. DJs with Bay Area crowds in other cities will already understand it.</p>",
            ]),
        ],
        "faq": [
            ("What is a function DJ?",
             "A DJ who plays parties and private events outside the regular club calendar. In Oakland those "
             "events are where many local records get their first real test."),
            ("Will a Bay Area record work in other states?",
             "Some do, often after a remix with an artist from the next market. Test it with DJs outside "
             "California before you assume the sound is too local."),
        ],
        "related": ["guides/how-songs-break-city-by-city", "guides/how-to-promote-a-rap-song",
                    "goals/get-club-plays", "promote/independent-music-promotion"],
    },
    "washington-dc": {
        "h1": "Music Promotion in Washington DC and the DMV",
        "title": "DMV Music Promotion: Reach DC, Maryland and Virginia DJs",
        "desc": "The DMV supports its own artists, from go-go bands to Afrobeats nights. See how to work DC, "
                "Prince George's County and Northern Virginia as one market.",
        "question": "How do I promote my music in DC, Maryland and Virginia?",
        "answer": "Work the whole region. A DJ may play DC on Friday, Prince George's County on Saturday and "
                  "Arlington on Sunday, with much of the same crowd following. Get the record to DJs who cover "
                  "that loop and it will travel without you paying for three separate campaigns.",
        "intro": "Washington is full of people who arrived last year and people whose families have been there for "
                 "generations, and they go to different parties. Local records are carried by the second group. "
                 "When the DMV decides an artist is theirs, it keeps turning up, which is why a base here can last "
                 "longer than a hit.",
        "sections": [
            (None, "Go-go is the test of whether you know the place", [
                "<p>Go-go is the official music of the District, and it is still a live music first. Bands "
                "cover current records in their own pocket. Getting a band to take on your song is one of the "
                "best things that can happen to it here. Send them the instrumental and the key, and be "
                "relaxed about what they change.</p>",
            ]),
            ("hip-hop", "Hip hop in the DMV", [
                "<p>Prince George's County and Southeast DC have produced much of the region's rap, with an "
                "offbeat flow that is recognizable anywhere. Local pride helps hometown artists and makes it "
                "slower for outsiders. A feature from a DMV artist shortens that road more than extra "
                "spending does.</p>",
            ]),
            ("rnb", "R&amp;B in the DMV", [
                "<p>The area has a large professional Black audience that goes out for R&amp;B, at happy hours, "
                "day parties and brunches. Those events begin early, and the music has to work while people "
                "talk. Howard University's homecoming in October fills the city with alumni who spend the "
                "weekend dancing, so plan an R&amp;B release ahead of it if you can.</p>",
            ]),
            ("afrobeats", "Afrobeats in the DMV", [
                "<p>Nigerian, Ghanaian and Ethiopian communities make this one of the strongest African music "
                "markets in the country. Parties in Silver Spring, Hyattsville and DC run year round and the "
                "DJs know each other. If you release from West Africa, include the DMV in your first group of "
                "cities. The <a href=\"/africa\">Africa hub</a> has country by country guides.</p>",
            ]),
            (None, "Baltimore is close, and separate", [
                "<p>Baltimore is under an hour away and has its own club music, DJs and radio. Plan it as its "
                "own market. We cover it with Philadelphia on the "
                "<a href=\"/promotion/music-promotion-northeast\">Northeast page</a>.</p>",
            ]),
        ],
        "faq": [
            ("What does DMV mean in music?",
             "DC, Maryland and Virginia. In practice it means the District, the Maryland counties around it and "
             "Northern Virginia, which share DJs, venues and radio."),
            ("Can an artist from outside the DMV break a record there?",
             "Yes, though it usually takes a local link such as a DJ, a band or a featured artist. Without one, "
             "expect the first few months to be slow."),
        ],
        "related": ["goals/get-booked-for-shows", "guides/how-to-get-radio-play",
                    "guides/how-songs-break-city-by-city", "promote/promote-my-single"],
    },
    "northeast": {
        "h1": "Music Promotion in Philadelphia, Baltimore and the Northeast",
        "title": "Philadelphia and Baltimore Music Promotion for New Records",
        "desc": "Philadelphia and Baltimore sit on one highway and judge records differently. See what each "
                "city's DJs listen for and how to plan a Northeast run between them.",
        "question": "How do I promote my music in Philadelphia and Baltimore?",
        "answer": "Use one road trip and two versions. Philadelphia responds to skill and songwriting. Baltimore "
                  "responds to tempo. Send Philadelphia DJs the original and give Baltimore DJs a club edit, then "
                  "visit both in the same week.",
        "intro": "New York and Washington take most of the attention on Interstate 95. The two cities between them "
                 "are cheaper to work, less crowded with new artists and quicker to give you an answer. For an "
                 "independent with a small budget, that can make them the better place to begin.",
        "sections": [
            ("philadelphia", "Philadelphia", [
                "<p>Philadelphia takes DJing seriously. The city gave hip hop some of its most respected "
                "turntablists, and its battle rap crowds listen to every line. A lazy second verse gets "
                "noticed. So does a strong one, and Philadelphia audiences are loud about records they "
                "believe in.</p>",
                "<p>The soul and neo soul tradition is just as deep, so an R&amp;B singer with a live band has a "
                "real advantage. Send a live clip with the record. College neighborhoods around Temple and "
                "Drexel give you parties during term time, when clubs downtown are harder to enter.</p>",
            ]),
            ("baltimore", "Baltimore", [
                "<p>Baltimore club is fast, usually around 130 beats a minute, chopped up and built for dancers. "
                "The city's DJs have been turning other people's songs into club records for more than thirty "
                "years. Let them. Commission an edit from a Baltimore producer and credit them in the title.</p>",
                "<p>A good edit also works in Philadelphia and in Newark, where related club styles grew up. "
                "One inexpensive remix can open rooms in three cities.</p>",
            ]),
            (None, "Planning a Northeast run", [
                "<p>Baltimore to Philadelphia is about two hours by road, and Philadelphia to New York is about "
                "two more. Book the smaller rooms first. Arrive in "
                "<a href=\"/promotion/music-promotion-new-york\">New York</a> with clips from both, and you are "
                "no longer an unknown artist asking for a favor. If you are heading south, continue to "
                "<a href=\"/promotion/music-promotion-washington-dc\">DC and the DMV</a>.</p>",
            ]),
        ],
        "faq": [
            ("Is Baltimore part of the DMV?",
             "People disagree, and many in Baltimore would say no. For promotion, plan it separately. The DJs, "
             "the sound and the radio are different from Washington."),
            ("Which city should I start with, Philadelphia or New York?",
             "Start in Philadelphia if you are unknown in both. You will get honest reactions at a lower cost "
             "and arrive in New York with something to show."),
        ],
        "related": ["guides/how-to-get-djs-to-play-my-song", "promotion/rnb-promotion",
                    "goals/get-booked-for-shows", "campaigns/60-day-release-plan"],
    },
    "south": {
        "h1": "Music Promotion in Dallas, Memphis, New Orleans and the South",
        "title": "Music Promotion in the South: Dallas, Memphis, New Orleans",
        "desc": "Each Southern city dances to something different. Compare Dallas, Memphis, New Orleans, "
                "Charlotte and Nashville, and choose the right one for your record.",
        "question": "Which Southern city should I promote my record in first?",
        "answer": "Match the record to the city. Dallas wants something to dance to, Memphis wants weight in the low "
                  "end, New Orleans wants call and response, Charlotte gives newer artists room and Nashville is "
                  "useful when the songwriting is the selling point.",
        "intro": "Artists often plan the South as Atlanta plus everywhere else. That misses the point of the region. "
                 "The cities below are easier to get a hearing in than Atlanta, and each one can carry a record "
                 "that the others would ignore.",
        "sections": [
            ("dallas", "Dallas", [
                "<p>Dallas crowds came up on the boogie era, when a song and its dance arrived together. DJs "
                "still favor records with an obvious move. Film the dance with people who are good at it and "
                "send the clip with the song. Fort Worth is close enough to play the same weekend, and "
                "<a href=\"/promotion/music-promotion-houston\">Houston</a> is the natural next stop.</p>",
            ]),
            ("memphis", "Memphis", [
                "<p>Producers everywhere still borrow from the dark, repetitive tapes Memphis made in the 1990s. "
                "A record aimed at the city should be simple and heavy. Mix the bass for a big room, keep the "
                "hook short and let the beat breathe. Clubs are the place to begin, because DJs there trust "
                "what they see on the floor.</p>",
            ]),
            ("new-orleans", "New Orleans", [
                "<p>Bounce is quick, full of instructions and impossible to ignore, and New Orleans DJs will put "
                "a bounce beat under almost anything. Ask for a bounce remix. Send the acapella to make it "
                "easy. Essence Festival in early July and Mardi Gras season both bring crowds, so have the "
                "remix finished a month earlier.</p>",
            ]),
            ("charlotte", "Charlotte", [
                "<p>Charlotte has grown quickly and many of its residents came from somewhere else. They bring "
                "broad taste and little loyalty to one local sound. Fewer artists compete for the DJs' "
                "attention, which makes it a sensible place to test a first single. College towns within a two "
                "hour drive extend the run.</p>",
            ]),
            ("nashville", "Nashville", [
                "<p>Nashville's hip hop and R&amp;B scene is smaller than its country business and shares the "
                "same studios and writers. Come for co-writes and publishing meetings and play the club and "
                "college nights while you are there. Gospel and Christian artists will find more working "
                "infrastructure here than in most cities this size.</p>",
            ]),
            (None, "Choosing one", [
                "<p>Look at your Spotify for Artists city list before you decide. If one of these places is "
                "already in your top ten without any effort, start there. If none is, pick by sound using the "
                "notes above and give it six weeks. "
                "<a href=\"/promotion/music-promotion-atlanta\">Atlanta</a> will still be there when you have "
                "proof to bring.</p>",
            ]),
        ],
        "faq": [
            ("Can I promote in several Southern cities at once?",
             "DJ servicing reaches all of them together. Your own follow up can't. Work one or two in person and "
             "let the others show you whether the record is moving."),
            ("Which Southern city is easiest for a new artist?",
             "Usually the one where you already know people. If you know nobody, Charlotte has less competition "
             "for DJs than Atlanta, Houston or Memphis."),
        ],
        "related": ["promotion/hip-hop-promotion", "campaigns/90-day-new-artist-launch",
                    "guides/music-metrics-that-actually-matter", "goals/get-club-plays"],
    },
    "midwest": {
        "h1": "Music Promotion in Detroit and the Midwest",
        "title": "Detroit Music Promotion: How Records Move in the Midwest",
        "desc": "Detroit rap sells itself without much national press. See how to get a record to Detroit DJs, "
                "where the sound travels next and what to send for each city.",
        "question": "How do I promote my music in Detroit?",
        "answer": "Get a local co-sign and release often. Detroit listeners follow artists who put out music "
                  "steadily, and its DJs and video channels support names they see every month. One expensive "
                  "single with nothing after it fades quickly here.",
        "intro": "Detroit has an independent rap economy that barely needs outside approval. Artists there "
                 "build a following through steady releases, videos and local shows before the press notices. For a new "
                 "artist the question is how to become part of that circuit and not stand beside it.",
        "sections": [
            ("hip-hop", "Hip hop in Detroit", [
                "<p>The Michigan sound is fast, with hard piano and bass, jokes, and rappers who come in slightly "
                "ahead of the beat. You don't have to copy it. You do need a record that can sit next to it in a "
                "set. Check your tempo against what Detroit DJs play now and offer an edit if you are far "
                "below it.</p>",
                "<p>Flint, Pontiac and Ypsilanti feed the same circuit. Artists there are often more open to a "
                "collaboration than the bigger Detroit names, and their audiences overlap.</p>",
            ]),
            (None, "Techno and ghettotech are still in the room", [
                "<p>Detroit invented techno, and the Movement festival brings that audience downtown every "
                "Memorial Day weekend. Ghettotech put rap vocals over the faster beats and older DJs still play "
                "it. If your song has a vocal that could survive at 150 beats a minute, send an acapella along "
                "with the main file.</p>",
            ]),
            (None, "Taking a Detroit record across the Midwest", [
                "<p>Toledo is an hour away and Cleveland under three. Milwaukee has a fast, handclap driven sound of its own "
                "that pairs well with Michigan rap. "
                "<a href=\"/promotion/music-promotion-chicago\">Chicago</a> is the largest market in the region "
                "and the most divided by style, so read that page before you go. Canada is across the bridge, "
                "and Windsor and Toronto DJs hear plenty of Detroit music. Canadian artists working in the "
                "other direction should see <a href=\"/ca/us-dj-promotion-for-canadian-artists\">U.S. promotion "
                "for Canadian artists</a>.</p>",
            ]),
        ],
        "faq": [
            ("How often should I release if I want a Detroit audience?",
             "Often enough to stay in the conversation. A new song or video every four to six weeks is a workable "
             "pace for most independents. Service the strongest ones to DJs and let the others live online."),
            ("Do Detroit DJs play artists from other cities?",
             "They do when the record fits the set. A feature or a producer from Michigan makes the first play "
             "much more likely."),
        ],
        "related": ["guides/how-many-songs-should-i-release", "promotion/youtube-music-promotion",
                    "promote/promote-my-mixtape", "guides/how-to-promote-a-rap-song"],
    },
}
