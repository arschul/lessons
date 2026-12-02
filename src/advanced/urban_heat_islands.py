"""Urban Heat Islands — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Urban_Heat_Islands_Student_Pack.pdf
  advanced/Urban_Heat_Islands_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/urban_heat_islands.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lesson_kit import (header, sec, part, L, kcard, nlist, stage, build,
                        ws, ex, wordbox, tbl, note, kgrid, pair)

LEVEL, TOPIC, PILL = "Advanced", "Urban Heat Islands", "B2+ / C1"
SLUG = "Urban_Heat_Islands"

# ═════════════════════════════ STUDENT PACK ═════════════════════════════════

# 1 — Interview warm-up
interview_qs = [
    "Describe the hottest place you have ever lived or visited. How did people cope with the heat?",
    "Some people say cities should use public space for parks; others say it should be used for housing. "
    "Which do you think is more important, and why?",
    "How has your neighborhood changed in the last ten years? Has it become more or less pleasant to live in?",
    "Do you think your city does enough to protect people during heat waves? What could it do better?",
    "If you could change one thing about the streets or buildings in your city to make summer more "
    "comfortable, what would it be? Why?",
]
ws1 = ws(
    sec(1, "Interview warm-up", "Speaking · Pairs"),
    "<p>Answer each question for about 45 seconds. No preparation time. After speaking, write a few key "
    "words or a short answer in the space.</p>",
    nlist([q + L(3) for q in interview_qs]),
    '<p style="margin-top:8pt"><b>While your partner speaks, write:</b></p>',
    "<p>One strong phrase they used:</p>", L(1),
    "<p>One moment they hesitated or repeated themselves:</p>", L(1),
)

# 2 — Topic vocabulary
VOCAB = [  # (word as shown, definition letter)
    ("absorb (heat)", "e"), ("impervious (surface)", "b"), ("canopy cover", "j"), ("mitigate", "h"),
    ("disproportionately", "g"), ("albedo", "f"), ("retrofit", "d"), ("exacerbate", "a"),
    ("vulnerable (populations)", "i"), ("cost-effective", "c"),
]
DEFS = {
    "a": "to make a problem worse",
    "b": "not allowing water to pass through",
    "c": "giving good results for the money spent",
    "d": "to add new parts or technology to an existing building",
    "e": "to take in and hold energy or liquid",
    "f": "how much light a surface reflects",
    "g": "to an unfairly or unusually large degree",
    "h": "to reduce how serious or harmful something is",
    "i": "easily harmed or affected",
    "j": "the area of ground shaded by tree leaves and branches",
}
BOX = ["absorb", "impervious", "canopy cover", "mitigate", "disproportionately",
       "albedo", "retrofit", "exacerbate", "vulnerable", "cost-effective"]
PARA_KEY = ["impervious", "absorb", "canopy cover", "exacerbate", "disproportionately",
            "vulnerable", "mitigate", "cost-effective", "retrofit"]
G = '<b>{}.</b> _____________'
para = (
    "In many cities, summer heat is becoming a serious problem. Asphalt and concrete are {1} surfaces, "
    "so rain cannot soak into them, and they {2} heat from the sun all day long. Neighborhoods with "
    "little {3} get almost no shade from trees. Waste heat from air conditioners can {4} the problem, "
    "making hot streets even hotter. Unfortunately, heat does not affect everyone equally: it affects "
    "the elderly and outdoor workers {5}, because these groups are especially {6}. So how can cities "
    "{7} the effect? Painting roofs white is a {8} solution, because it is cheap and quick. Green roofs "
    "also work well, but it can be expensive to {9} older buildings so that they can carry the extra weight."
)
for i in range(1, 10):
    para = para.replace("{%d}" % i, G.format(i))

ws2 = ws(
    sec(2, "Topic vocabulary", "Vocabulary · Reading"),
    part("A", "Match each word (1–10) to its definition (a–j). Number 0 is an example."),
    ex("Example: 0. urban → <b>k</b> (relating to a city)"),
    pair(tbl(["#", "Word", "Answer"], [[("0.", "ex"), ("urban", "ex"), ("<b>k</b>", "ex")]]
             + [[f"{i}.", w, ""] for i, (w, _) in enumerate(VOCAB, 1)],
             cls="tall", widths=["14%", "62%", "24%"], numcol=True),
         tbl(["", "Definition"], [[k, v] for k, v in DEFS.items()] + [[("k", "ex"), ("relating to a city", "ex")]],
             cls="tall", widths=["12%", "88%"], numcol=True)),
    part("B", "Complete the paragraph with the words from Part A."),
    wordbox(BOX, struck={"albedo"}),
    ex("Example: Dark roofs have a low <b>albedo</b>, so they reflect very little sunlight."),
    f'<p style="text-align:justify;line-height:2.35">{para}</p>',
)

# 3 — Academic lecture (notes) + questions
GN = '<b>{}</b>&nbsp;______________'
NOTES = [  # (section, notes with gaps); answers in LISTEN_KEY
    ("Definition", "biggest difference measured: up to about " + GN.format(1) + " °C warmer"),
    ("Cause 1: surfaces", "asphalt, " + GN.format(2) + " and dark roofs<br>low " + GN.format(3)
     + " → reflect very little sunlight"),
    ("Cause 2: vegetation", "plants release water " + GN.format(4) + "<br>trees also provide "
     + GN.format(5)),
    ("Cause 3: human activity", GN.format(6) + " heat from cars, air conditioners and factories"),
    ("Who is affected", "in the US, heat = the leading " + GN.format(7) + "-related cause of death"),
    ("Solution 1: trees and parks", "increase " + GN.format(8) + " cover; extra benefit → cleaner air"),
    ("Solution 2: cool roofs", "paint roofs white or use " + GN.format(9) + " materials; relatively cheap and quick"),
    ("Solution 3: green roofs", "roofs covered with plants"),
    ("Conclusion", "strategies adapted to local " + GN.format(10)),
]
LISTEN_KEY = [  # (answer, what the professor says)
    ("10 / ten", "up to around ten degrees Celsius warmer than the nearby countryside"),
    ("concrete", "covered in asphalt, concrete, and dark roofs"),
    ("albedo", "dark materials also have a low albedo"),
    ("vapor", "they release water vapor"),
    ("shade", "trees also provide shade"),
    ("waste", "they all release waste heat"),
    ("weather", "the leading weather-related cause of death"),
    ("canopy", "increasing canopy cover"),
    ("reflective", "painting roofs white or using reflective materials"),
    ("conditions", "a combination of strategies, adapted to local conditions"),
]
ws3 = ws(
    sec(4, "Academic lecture", "Listening · Note completion"),
    part("A", "Before you listen. What do you think makes cities hotter than the countryside? Write two ideas."),
    nlist([L(1), L(1)]),
    part("B", "First listening. Write the main idea of the lecture in one sentence."),
    L(2),
    part("C", "Second listening. Complete the notes. Write ONE WORD AND/OR A NUMBER for each answer."),
    note("How to complete the notes", [
        "Before you listen, read the notes (1 minute). For each gap, decide what you need: a number, a noun "
        "or an adjective.",
        "Write ONE WORD AND/OR A NUMBER in each gap, exactly as you hear it. Spelling counts.",
        "The gaps follow the order of the lecture. If you miss one, leave it and listen for the next.",
    ]),
    tbl(["Section", "Notes"],
        [[("Example:<br>Definition", "ex"),
          ("urban heat island = city area significantly warmer than the surrounding <b>rural</b> areas", "ex")]]
        + [[f'<div style="line-height:2.3">{x}</div>' for x in row] for row in NOTES],
        cls="tall", widths=["27%", "73%"]),
)

QS = [
    ("What is the lecture mainly about?",
     ["Why rural areas are cooling faster than cities",
      "The causes and effects of urban heat islands and ways to reduce them",
      "The history of air conditioning in large cities",
      "Why green roofs are the best solution to urban heat"]),
    ("According to the professor, when is the temperature difference between cities and the countryside "
     "often largest?", ["In the early afternoon", "On windy days", "At night", "In the winter"]),
    ("What does the professor say impervious surfaces are?",
     ["Surfaces that reflect most sunlight", "Surfaces that water cannot soak into",
      "Surfaces covered with plants", "Surfaces that cool down quickly"]),
    ("According to the professor, why do cities often stay warm after sunset?",
     ["Air conditioners are used more at night.", "Trees release warm water vapor at night.",
      "Wind carries warm air in from the countryside.",
      "Dark surfaces slowly release heat they absorbed during the day."]),
    ("Why does the professor mention sweating?",
     ["To explain how plants cool the air through evaporation",
      "To describe the health effects of heat on outdoor workers",
      "To recommend that people drink more water in summer",
      "To show that humans adapt to heat better than plants"]),
    ('Why does the professor describe an "ironic loop"?',
     ["Factories produce goods that make cities hotter.",
      "Hotter cities lead to more air conditioning, which makes them hotter still.",
      "Trees need water, but cities have less rain.",
      "Cool roofs reflect heat back onto the roofs themselves."]),
    ("Which group does the professor NOT mention as especially affected by urban heat?",
     ["The elderly", "Outdoor workers", "People without air conditioning", "Young children"]),
    ("What can be inferred about lower-income neighborhoods?",
     ["They use more air conditioning than wealthier areas.",
      "Their surfaces have a higher albedo than other areas.",
      "Planting more trees there could reduce heat-related health risks.",
      "They are usually located far from the city center."]),
    ("What drawback of green roofs does the professor mention?",
     ["They can reflect heat onto pedestrians.", "They take years to grow.",
      "Older buildings may need to be retrofitted to support them.", "They increase the risk of flooding."]),
    ("What is the professor's attitude toward the three strategies?",
     ["She is confident that cool roofs alone can solve the problem.",
      "She thinks each has limitations and that cities need a combination.",
      "She doubts that any of them reduces temperatures.",
      "She prefers green roofs, whatever the cost."]),
]
KEY_3D = ["b", "c", "b", "d", "a", "b", "d", "c", "c", "b"]


def mc(q, opts):
    o = "<br>".join(f"{l}. {t}" for l, t in zip("abcd", opts))
    return f'{q}<div class="opts">{o}</div>'


ws3q = ws(
    sec(4, "Academic lecture — questions", "Listening"),
    part("D", "Use your notes only. Circle the best answer (a, b, c or d)."),
    nlist([mc(q, o) for q, o in QS], cls="two"),
)

# 4 — City council debate
CARDS = [
    ("Advocate", "Trees and parks",
     "trees cool the street where people walk, provide shade, clean the air, and are very popular with voters.",
     "trees take many years to grow, need space in crowded streets, and need water during droughts."),
    ("Advocate", "Cool roofs",
     "painting roofs white or using reflective materials is cheap and fast, and helps people in buildings "
     "without air conditioning.",
     "reflective surfaces can bounce heat and glare onto pedestrians, and the benefit is less visible to voters."),
    ("Advocate", "Green roofs",
     "they cool buildings, absorb rainwater, reduce flooding, and support wildlife.",
     "they are expensive to install and maintain, and older buildings may need to be retrofitted to support "
     "the weight."),
    ("Advocate", "Cool pavements",
     "light-colored or water-permeable coatings on roads, sidewalks and parking lots cool the ground right "
     "where people walk, and can be added during normal road repairs.",
     "coatings wear off under heavy traffic and must be reapplied, they can cause glare for drivers, and "
     "there is less research on them than on trees."),
    ("Advocate", "Cooling centers and heat alerts",
     "air-conditioned public spaces (libraries, community centers) and text-message warnings protect "
     "vulnerable people immediately, and they use buildings the city already has.",
     "they treat the symptoms, not the cause; people must travel to reach them; and they do not make the "
     "city any cooler."),
]
cards_html = "".join(
    f'<div class="card"><div class="role">{r.upper()}</div><div class="cn">{n}</div>'
    f"<p><b>Your strengths:</b> {s}</p><p><b>Expect criticism:</b> {c}</p></div>"
    for r, n, s, c in CARDS
) + ('<div class="card solid"><div class="role">CHAIR</div><div class="cn">Council Chair</div>'
     "<p><b>Your job:</b> give each advocate 1 minute, then ask hard questions: How quickly will we see "
     "results? Who benefits most? What happens if it fails?</p>"
     "<p>At the end, choose ONE option and explain your decision in 30 seconds.</p></div>")
ws4 = ws(
    sec(5, "City council debate", "Speaking · Groups"),
    part("A", "60-second summary."),
    "<p>Plan for 1 minute using your notes and your Part D answers, then summarize the lecture to your partner. Cover: what an "
    "urban heat island is, two causes, who is most affected, and the professor's conclusion.</p>",
    part("B", "Role cards."),
    note("How the debate works", [
        "Read the situation below. Your teacher gives you ONE card.",
        "<b>Advocates:</b> read your card and plan a 1-minute pitch (2 min). <b>Chair:</b> plan your questions.",
        "Each advocate pitches for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
        "Open discussion: the Chair asks hard questions and advocates respond to each other.",
        "The Chair chooses ONE option and explains the decision in 30 seconds.",
    ]),
    ex("Example pitch opening: The main advantage of trees is that <b>they cool the street where people walk</b>. "
       "While it's true that <b>they take years to grow</b>, in the long run they are the most popular choice with voters."),
    '<div class="bar"><b>The situation.</b> Your city has budget for ONE heat-reduction program in the '
    "next five years. The council meets today.</div>",
    '<p class="muted small">✂ Cut along the dashed lines. One card per student.</p>',
    f'<div class="cards">{cards_html}</div>',
    '<div class="note" style="margin-top:8pt"><div class="nt small" style="letter-spacing:2pt">USEFUL LANGUAGE</div>'
    '<span class="serif" style="font-style:italic">The main advantage is that… / While it\'s true that…, … / '
    "I'd argue that… / That's a fair point, but… / In the long run…</span></div>",
)

# 5 — Hedging and concession
DISCOVERY = [
    "That's largely why cities stay warm after sunset.",
    "Lower-income neighborhoods tend to be hotter than wealthier ones.",
    "Increasing canopy cover is probably the most popular approach. The downside is that trees take years to grow.",
    "Some studies suggest cool roofs can noticeably reduce indoor temperatures.",
    "Although green roofs cool buildings and absorb rainwater, they're more expensive to install.",
    "Reflective surfaces can sometimes bounce heat onto pedestrians.",
]
REWRITE = [
    "Trees solve the urban heat problem.",
    "Cool roofs always reduce temperatures.",
    "Poor neighborhoods are hotter than rich ones.",
    "Green roofs are too expensive for any city.",
    "Air conditioning causes urban heat islands.",
    "Cities will be 10 degrees hotter by 2050.",
]
BUILD = [
    "tend to / neighborhoods / hotter / lower-income / be",
    "suggest / some studies / that / cool roofs / reduce / can / indoor temperatures",
    "although / expensive / green roofs / are / they absorb rainwater",
    "is / probably / tree planting / the most popular / approach",
    "that / the downside / is / trees / take years / to grow",
]
ws5 = ws(
    sec(6, "Hedging and concession", "Grammar"),
    part("A", "Discovery. Underline the words that make each statement less absolute or that admit a weakness."),
    ex("Example: On average, the difference <b>may be</b> just a few degrees."),
    nlist(DISCOVERY, cls="tight"),
    tbl(["Hedges (less certain)", "Concession (admitting the other side)"], [
        ["tend to, probably, likely", "although / even though + clause"],
        ["may, might, could, can sometimes", "while it's true that…"],
        ["some studies suggest / research indicates", "admittedly, …"],
        ["largely, to some extent, in many cases", "the downside is that…"],
        ["it could be argued that…", "despite + noun / -ing"],
    ], cls="compact", widths=["50%", "50%"]),
    part("B", "Rewrite these overconfident claims in academic style. Use a different hedge each time."),
    ex("Example: Trees always cool the street. → Trees <b>can often</b> cool the street."),
    nlist([c + L(1, short=True) for c in REWRITE]),
    part("C", "Build a Sentence. Put the chunks in the correct order. Add punctuation."),
    note("How to build a sentence", [
        "Use every chunk once. Add no new words.",
        "Find the subject and main verb first, then place the other chunks.",
        "Start with a capital letter and end with a period.",
    ], inline=True),
    ex("Example: stay / cities / tend to / warm at night → <b>Cities tend to stay warm at night.</b>"),
    nlist([b + L(1, short=True) for b in BUILD]),
)

# 6 — Academic Discussion post
CHECKS_L = ["States a clear position early", "Adds a new idea, not a repeat of Maya or Lucas",
            "Supports it with a reason and a specific example", "Uses at least two hedges (underline them)"]
CHECKS_R = ["Uses at least one concession", "Uses at least two words from Worksheet 2", "100 words or more"]
ws6 = ws(
    sec(7, "Academic Discussion post", "Writing · 10 min"),
    "<p><b>Time: 10 minutes. Minimum: 100 words.</b> Use at least two hedges and one concession.</p>",
    '<div class="bar"><b>Professor Alvarez:</b> Many cities are considering laws that would require cool '
    "roofs or green roofs on all new buildings. Supporters say this is the most effective way to fight urban "
    "heat. Critics say the money would be better spent elsewhere, for example on planting street trees. What "
    "do you think? Why?</div>",
    '<div class="bar soft"><b>Maya:</b> I support the roof requirement. New buildings are the cheapest place '
    "to add these features, because you don't have to retrofit anything. Over time, every new rooftop adds "
    "up, and the whole city benefits.</div>",
    '<div class="bar soft"><b>Lucas:</b> I disagree. Roofs mainly help the people inside the building. Heat '
    "is most dangerous at street level, for people waiting for buses or working outside. Street trees "
    "protect those people directly, so I think they are a better investment.</div>",
    '<p style="margin-top:8pt"><b>Your response:</b></p>', L(13),
    part("✓", "Peer review checklist. Tick each box for your partner's post."),
    '<div class="checks"><div>' + "<br>".join("☐ " + c for c in CHECKS_L) + "</div><div>"
    + "<br>".join("☐ " + c for c in CHECKS_R) + "</div></div>",
    '<p style="margin-top:8pt">One thing your partner did well:</p>', L(1),
    "<p>One thing to improve:</p>", L(1),
)

# 7 — Homework
ws7 = ws(
    sec(8, "Homework — Write an Email", "About 120 words"),
    '<div class="bar">Your city council is asking residents for ideas to reduce summer heat. Write an email '
    "to Councilor Ribeiro. In your email:"
    '<ul style="margin:2pt 0 0;padding-left:14pt">'
    "<li>describe a place in your neighborhood that gets uncomfortably hot</li>"
    "<li>propose ONE solution from today's lesson</li>"
    "<li>explain why it would be cost-effective for that location</li></ul></div>",
    "<p>Use a polite, formal register, at least one hedge and two words from Worksheet 2.</p>",
    '<p style="margin-top:6pt"><b>To:</b> <span class="inline-line">councilor.ribeiro@city.gov</span>'
    '&nbsp;&nbsp;&nbsp;&nbsp;<b>Subject:</b> <span class="inline-line" style="min-width:170pt">&nbsp;</span></p>',
    L(22),
)

# ── Reading passage (Worksheet 3) ──
READ_TITLE = "Reading the Thermometer"
READ_SUB = "Two centuries of research into why cities are warmer"
READ = [
    ("A", "In the early nineteenth century, a London pharmacist named Luke Howard began keeping a remarkably careful "
          "weather diary. Howard is best remembered today for giving clouds the names we still use, such as cumulus "
          "and stratus, but his temperature records may be his more important legacy. For years he compared readings "
          "taken in the city with readings from the surrounding countryside, and in his book <i>The Climate of "
          "London</i>, published between 1818 and 1820, he reported that the city was consistently warmer. The "
          "difference, he noticed, was smallest during the day and largest at night. He had no university position "
          "and no modern instruments, yet his conclusion has been confirmed by almost every study since."),
    ("B", "For more than a century after Howard, progress was slow. Official weather stations were few, and many were "
          "deliberately placed in open fields or, later, at airports, precisely to avoid the influence of buildings. "
          "In 1927 the Austrian scientist Wilhelm Schmidt tried a different approach: he mounted a thermometer on a "
          "car and drove across Vienna, taking readings as he went. These mobile surveys showed something fixed "
          "stations could not. Urban heat was not spread evenly across a city; it rose and fell from one district to "
          "the next, and sometimes from one street to the next."),
    ("C", "The arrival of satellites in the 1970s seemed to offer a complete picture at last. Instruments in orbit can "
          "measure the heat given off by every roof, road and park in a city in a single image. However, these images "
          "record the temperature of surfaces, not of the air. On a sunny afternoon, a dark roof can be thirty degrees "
          "hotter than the air a few meters above it. Researchers therefore distinguish between a surface heat island "
          "and an air heat island. The two are related, but a satellite map can make some neighborhoods look far more "
          "extreme than the air there really is, and it says little about conditions at night, when the air heat "
          "island is strongest."),
    ("D", "Because people breathe the air rather than the road surface, scientists have looked for cheaper ways to measure "
          "air temperature where people actually live. Since the late 2010s, many cities have run heat-mapping "
          "campaigns that depend on volunteers. On one of the hottest days of the year, residents attach low-cost "
          "sensors to their cars or bicycles and follow set routes in the morning, afternoon and evening. Thousands of "
          "readings are then combined into a detailed map. The results have often surprised local officials: "
          "neighborhoods only a few kilometers apart can differ by as much as ten degrees Celsius. The hottest areas "
          "tend to combine large paved surfaces with very few trees, and they are disproportionately home to "
          "lower-income residents."),
    ("E", "Some cities have used such evidence to act. In Medellín, Colombia, planners identified streets and "
          "waterways that trapped heat and, beginning in 2016, converted them into a network of green corridors "
          "planted with trees, shrubs and climbing plants. The program also trained residents from disadvantaged "
          "backgrounds as gardeners to maintain the new planting. City officials report that temperatures along the "
          "corridors have fallen by around two degrees, and the project has received international awards. Its "
          "supporters point out that the corridors cost far less than the large engineering projects many cities "
          "consider, although trees need years of care before they provide full shade."),
    ("F", "The need for this kind of action is growing. As climate change makes heat waves more frequent, the extra "
          "warmth of cities will be added to temperatures that are already dangerous. Many researchers now argue that "
          "the main challenge is no longer measurement. Two centuries after Howard first noticed that London was "
          "warmer than its surroundings, the causes of urban heat are well understood; what remains uncertain is "
          "whether cities will use that knowledge quickly enough. Data, they insist, only matters if it changes what "
          "gets built."),
]
RTASKS = [
    {"type": "headings",
     "list": ["Taking measurements on the move", "Old knowledge, new urgency",
              "The value of an amateur's careful records", "A view from space, and its limits",
              "How heat affects human health", "Volunteers fill the gaps in the data",
              "A city that turned its roads into shade", "Experts disagree over satellite accuracy"],
     "ex": ("A", 2),
     "items": [
         {"q": "B", "a": "i", "p": "B", "quote": "he mounted a thermometer on a car and drove across Vienna",
          "why": "The paragraph is about mobile car surveys. Not iii: the careful amateur is Howard, in A. Not viii: "
                 "satellites appear only in C."},
         {"q": "C", "a": "iv", "p": "C",
          "quote": "these images record the temperature of surfaces, not of the air",
          "why": "Satellites are useful but limited. Not viii: no experts disagree; the paragraph explains what the "
                 "images can and cannot show."},
         {"q": "D", "a": "vi", "p": "D", "quote": "many cities have run heat-mapping campaigns that depend on volunteers",
          "why": "Volunteers collect cheap air readings. Not v: the paragraph mentions where people live, but says "
                 "nothing about illness or the body."},
         {"q": "E", "a": "vii", "p": "E", "quote": "converted them into a network of green corridors",
          "why": "Medellín planted streets and waterways. Not ii: E describes one city's action, not the general "
                 "urgency of the problem."},
         {"q": "F", "a": "ii", "p": "F",
          "quote": "the causes of urban heat are well understood; what remains uncertain is whether cities will use "
                   "that knowledge quickly enough",
          "why": "Knowledge since Howard (old) plus climate change (urgency). Not v: heat waves are called dangerous, "
                 "but health effects are not the topic."},
     ]},
    {"type": "tfng",
     "ex": ("Luke Howard compared temperatures in London with those outside the city.", "TRUE"),
     "items": [
         {"q": "Howard found that the city was warmest compared with the countryside during the day.", "a": "FALSE",
          "p": "A", "quote": "was smallest during the day and largest at night",
          "why": "The passage says the opposite: the difference was largest at night."},
         {"q": "Wilhelm Schmidt's method was soon adopted by scientists in other countries.", "a": "NOT GIVEN",
          "p": "B", "quote": "In 1927 the Austrian scientist Wilhelm Schmidt tried a different approach",
          "why": "We learn what Schmidt did in Vienna, but nothing about whether others copied him."},
         {"q": "Satellite images show the temperature of surfaces rather than of the air people breathe.",
          "a": "TRUE", "p": "C", "quote": "these images record the temperature of surfaces, not of the air",
          "why": "A direct paraphrase. It is not FALSE: the paragraph never says satellites measure air temperature."},
         {"q": "Many researchers believe that collecting more data is now the main challenge.", "a": "FALSE",
          "p": "F", "quote": "the main challenge is no longer measurement",
          "why": "Researchers say the opposite: the challenge is action, not more measurement."},
     ]},
    {"type": "summary",
     "title": "Mapping heat street by street",
     "box": [("A", "volunteers"), ("B", "surprising"), ("C", "shade"), ("D", "lower-income"), ("E", "fallen"),
             ("F", "wealthy"), ("G", "risen"), ("H", "satellites"), ("I", "predictable"), ("J", "wind")],
     "ex": "A",
     "text": "In many cities, {0} attach low-cost sensors to cars and bicycles and follow set routes on a hot day. "
             "The maps they produce are often {1}: areas a few kilometers apart can differ by ten degrees. The "
             "hottest places have large paved surfaces and little {2}, and many of the people who live there are "
             "{3}. In Medellín, green corridors were planted along streets and waterways, and officials say "
             "temperatures there have {4}.",
     "items": [
         {"a": "B", "p": "D", "quote": "The results have often surprised local officials",
          "why": "Results that surprise people are <i>surprising</i>; <i>predictable</i> (I) means the opposite."},
         {"a": "C", "p": "D", "quote": "large paved surfaces with very few trees",
          "why": "Few trees means little <i>shade</i>. <i>Wind</i> (J) is never mentioned."},
         {"a": "D", "p": "D", "quote": "disproportionately home to lower-income residents",
          "why": "<i>Wealthy</i> (F) is the opposite of what the passage says."},
         {"a": "E", "p": "E", "quote": "temperatures along the corridors have fallen by around two degrees",
          "why": "<i>Risen</i> (G) contradicts the passage. Fits grammatically after <i>have</i>."},
     ]},
]

# ── Academic Reading (IELTS Academic task types) ──────────────────────────────
RTYPE_NAMES = {
    "tfng": "True / False / Not Given", "headings": "Matching headings",
    "matchinfo": "Matching information", "features": "Matching features",
    "sentcomp": "Sentence completion", "summary": "Summary completion",
    "mc": "Multiple choice", "short": "Short-answer questions",
    "table": "Table completion", "flow": "Flow-chart completion",
}
ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"]
BLANK = '<span class="inline-line" style="min-width:{}pt">&nbsp;</span>'


def _gap(n, w=70):
    return f"<b>{n}</b> " + BLANK.format(w)


def _exgap(a):
    return f'<span class="serif" style="font-style:italic;color:#8a8a8a">(0) <b>{a}</b></span>'


def _fill(text, start, ex_ans=None, w=70):
    """Replace {0} with the example answer and {1}, {2}… with numbered gaps (local index → question number)."""
    if ex_ans is not None:
        text = text.replace("{0}", _exgap(ex_ans))
    for k in range(1, 21):  # each table cell / flow step holds only some of the gaps
        text = text.replace("{%d}" % k, _gap(start + k - 1, w))
    return text


def _rows(items, start, ans_w=60):
    """Numbered statements, each followed by an answer blank."""
    return nlist([f'{it["q"]} &nbsp;' + BLANK.format(ans_w) for it in items], start=start, cls="tight")


TFNG_NOTE = ('<div class="note" style="padding:4pt 9pt"><b>TRUE</b> if the statement agrees with the information'
             ' &nbsp;·&nbsp; <b>FALSE</b> if the statement contradicts the information &nbsp;·&nbsp; '
             '<b>NOT GIVEN</b> if there is no information on this</div>')


def rtask_html(t, start, letter):
    n = len(t["items"])
    end = start + n - 1
    q = f"Questions {start}–{end}"
    ty, items = t["type"], t["items"]
    if ty == "tfng":
        return (part(letter, f"{q}. Do the following statements agree with the information given in the passage? "
                             "Write TRUE, FALSE or NOT GIVEN.")
                + TFNG_NOTE + ex(f"Example: 0. {t['ex'][0]} → <b>{t['ex'][1]}</b>") + _rows(items, start))
    if ty == "headings":
        exl, exi = t["ex"]
        heads = "".join(
            f'<div><b style="display:inline-block;width:20pt;color:#8a8a8a">{ROMAN[i]}</b>'
            + (f"<s>{h}</s>" if i == exi else h) + "</div>" for i, h in enumerate(t["list"]))
        paras = ", ".join(it["q"] for it in items)
        return (part(letter, f"{q}. The passage has paragraphs {READ[0][0]}–{READ[-1][0]}. Choose the correct heading "
                             f"for paragraphs {items[0]['q']}–{items[-1]['q']} from the list below. Write the correct "
                             f"number, i–{ROMAN[len(t['list']) - 1]}. You will not use every heading.")
                + f'<div class="note" style="padding:5pt 9pt"><div class="nt">List of headings</div>{heads}</div>'
                + ex(f"Example: Paragraph {exl} → <b>{ROMAN[exi]}</b>")
                + nlist([f"Paragraph {it['q']} &nbsp;" + BLANK.format(50) for it in items], start=start, cls="tight"))
    if ty == "matchinfo":
        return (part(letter, f"{q}. Which paragraph contains the following information? Write the correct letter, "
                             f"{READ[0][0]}–{READ[-1][0]}. You may use any letter more than once.")
                + ex(f"Example: 0. {t['ex'][0]} → <b>{t['ex'][1]}</b>") + _rows(items, start, 40))
    if ty == "features":
        ppl = "".join(f'<div><b style="display:inline-block;width:14pt">{l}</b>{p}</div>' for l, p in t["people"])
        last = t["people"][-1][0]
        return (part(letter, f"{q}. Look at the following statements and the list of people below. Match each "
                             f"statement with the correct person, A–{last}. You may use any letter more than once.")
                + f'<div class="note" style="padding:5pt 9pt"><div class="nt">List of people</div>{ppl}</div>'
                + ex(f"Example: 0. {t['ex'][0]} → <b>{t['ex'][1]}</b>") + _rows(items, start, 40))
    if ty == "sentcomp":
        return (part(letter, f"{q}. Complete the sentences below. Choose NO MORE THAN {t.get('limit', 'TWO WORDS')} "
                             "from the passage for each answer.")
                + ex(f"Example: 0. {t['ex'][0].replace('___', '<b>' + t['ex'][1] + '</b>')}")
                + nlist([it["q"].replace("___", BLANK.format(80)) for it in items], start=start, cls="tight"))
    if ty == "summary":
        box = [f"{l}\u00a0{w}" for l, w in t["box"]]
        exl = t["ex"]
        struck = {f"{l}\u00a0{w}" for l, w in t["box"] if l == exl}
        return (part(letter, f"{q}. Complete the summary using the list of words, A–{t['box'][-1][0]}, below. Write "
                             "the correct letter. You will not use every word.")
                + wordbox(box, struck=struck)
                + f'<div class="sub" style="text-align:center;margin:6pt 0 3pt">{t["title"]}</div>'
                + f'<p style="text-align:justify;line-height:2.1">{_fill(t["text"], start, exl, 34)}</p>')
    if ty == "mc":
        def mcq(qq, opts):
            return ('<div style="display:inline-block;width:100%">' + qq + '<div class="opts">'
                    + "<br>".join(f"{l} &nbsp;{o}" for l, o in zip("ABCD", opts)) + "</div></div>")
        eq, eo, ea = t["ex"]
        return (part(letter, f"{q}. Choose the correct letter, A, B, C or D.")
                + ex(f"Example: 0. {eq} → <b>{ea}</b> ({eo['ABCD'.index(ea)]})")
                + nlist([mcq(it["q"], it["opts"]) for it in items], start=start, cls="two"))
    if ty == "short":
        return (part(letter, f"{q}. Answer the questions below. Choose NO MORE THAN {t.get('limit', 'THREE WORDS AND/OR A NUMBER')} "
                             "from the passage for each answer.")
                + ex(f"Example: 0. {t['ex'][0]} → <b>{t['ex'][1]}</b>")
                + nlist([f'{it["q"]}<br>' + BLANK.format(150) for it in items], start=start, cls="tight"))
    if ty == "table":
        rows = [[(_fill(c, start, t["ex"]) if j else c) for j, c in enumerate(r)] for r in t["rows"]]
        return (part(letter, f"{q}. Complete the table below. Choose NO MORE THAN {t.get('limit', 'TWO WORDS')} from "
                             "the passage for each answer.")
                + f'<div class="sub" style="text-align:center;margin:6pt 0 0">{t["title"]}</div>'
                + tbl(t["head"], rows, widths=t.get("widths")))
    if ty == "flow":
        boxes = '<div style="text-align:center;color:#8a8a8a;line-height:1">↓</div>'.join(
            f'<div style="border:0.7pt solid #9a9a9a;border-radius:4pt;padding:4pt 8pt;margin:0 50pt">'
            f'{_fill(s, start, t["ex"])}</div>' for s in t["steps"])
        return (part(letter, f"{q}. Complete the flow-chart below. Choose NO MORE THAN {t.get('limit', 'TWO WORDS')} "
                             "from the passage for each answer.")
                + f'<div class="sub" style="text-align:center;margin:6pt 0 4pt">{t["title"]}</div>' + boxes)
    raise ValueError(ty)


_rs = []
_n = 1
for _i, _t in enumerate(RTASKS):
    _rs.append(rtask_html(_t, _n, "ABC"[_i]))
    _t["start"] = _n
    _n += len(_t["items"])
assert _n == 14, f"reading must have 13 questions, has {_n - 1}"

ws_read = ws(
    sec(3, "Academic reading", "Reading · 20 min"),
    "<p>You should spend about <b>20 minutes</b> on <b>Questions 1–13</b>, which are based on the passage below. "
    "The questions are on the next page.</p>",
    f'<div class="serif" style="font-weight:bold;font-size:12pt;text-align:center;margin:8pt 0 1pt">{READ_TITLE}</div>',
    f'<div class="muted" style="text-align:center;font-style:italic;margin-bottom:6pt">{READ_SUB}</div>',
    "".join(f'<div style="display:flex;margin:0 0 5pt"><b style="flex:0 0 14pt;font-size:9pt">{l}</b>'
            f'<div style="flex:1;text-align:justify">{p}</div></div>' for l, p in READ),
)
ws_readq = ws(sec(3, "Academic reading — questions", "Reading"), *_rs)
ws_readq = ws_readq.replace('<span class="n">', '<span class="n" style="flex:0 0 19pt">')

READ_TYPES = ", ".join(RTYPE_NAMES[t["type"]] for t in RTASKS)


def _key_table():
    cg = "".join(f'<col style="width:{w}">' for w in ["4%", "13%", "41%", "42%"])
    th = "".join(f"<th>{h}</th>" for h in ["#", "Ans.", "Evidence (paragraph: text)", "Why other answers are wrong"])
    trs = []
    for t in RTASKS:
        trs.append(f'<tr><td colspan="4" style="background:#f6f6f6"><b>Questions {t["start"]}–'
                   f'{t["start"] + len(t["items"]) - 1} · {RTYPE_NAMES[t["type"]]}</b></td></tr>')
        for k, it in enumerate(t["items"]):
            trs.append(f'<tr style="page-break-inside:avoid"><td class="n">{t["start"] + k}</td><td><b>{it["a"]}</b></td>'
                       f'<td><b>{it["p"]}</b>: “{it["quote"]}”</td><td>{it["why"]}</td></tr>')
    return (f'<table class="t compact"><colgroup>{cg}</colgroup><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(trs)}</tbody></table>')


key_read = _key_table()
# the reading key is long: let it run on to the next page instead of leaving a gap
READ_KEYCARD = kcard("3", "Reading — answers and evidence", key_read).replace(
    '<div class="kcard ', '<div style="page-break-inside:auto" class="kcard ', 1)

READ_STAGE = [
    "Lead-in and gist (2 min): students cover the questions page, read the title and the first sentence of each "
    "paragraph, and tell a partner in one sentence what the passage is about.",
    f"Timed task (20 min): exam conditions, no dictionaries. Questions 1–13 use three IELTS Academic task types: "
    f"{READ_TYPES}. Before the timer starts, remind students that <b>FALSE</b> means the passage says the "
    "opposite, while <b>NOT GIVEN</b> means it says nothing either way; and that completion answers must be "
    "copied from the passage, spelled correctly and within the word limit. Each task has an example (0).",
    "Check (3 min): read out the answers. Students mark their own work, then go through only the items most "
    "of the class missed, using the evidence and the explanations in the key.",
]


# ── Cover page data ──
COVER = {'about': "Cities are usually warmer than the countryside around them, especially at night. Roads, roofs and walls soak up the sun's heat during the day and release it slowly after dark, while trees and open soil, which cool the air, are often in short supply. This effect, called an urban heat island, makes summers harder to bear and heat waves more dangerous. In this lesson you will explore why it happens, who suffers most, and what cities can do about it.", 'facts': [('Hot enough to burn', 'On a summer afternoon, dark pavement can reach about 50–65 °C, hot enough to burn bare feet.', 'US Environmental Protection Agency (EPA), heat island basics: pavements 120–150 °F.'),
    ('Worse after sunset', 'In the evening, a large city can be up to about 12 °C warmer than the countryside around it.', 'US EPA: city–rural difference of up to 22 °F in the evening.'),
    ('Painting the streets', 'Phoenix, Arizona, has coated many streets with a light-colored seal. At noon, the coated surfaces were about 6–7 °C cooler than normal asphalt.', 'City of Phoenix / ASU Cool Pavement study, 2020–2022: 10.5–12 °F cooler surfaces.'),
    ('Shady schoolyards', 'Paris has been turning asphalt schoolyards into green “oasis” playgrounds with trees and fountains, which neighbors can also use during heat waves.', 'City of Paris OASIS schoolyards program, started in 2018.')], 'words': [('asphalt', 'n.', '/ˈæs.fɔːlt/', 'the black material used to cover roads', 'The new parking lot is covered in fresh asphalt.'),
    ('evaporation', 'n.', '/ɪˌvæp.əˈreɪ.ʃən/', 'the process of a liquid changing into gas', 'Evaporation from the lake cools the air on hot days.'),
    ('shrub', 'n.', '/ʃrʌb/', 'a small, low plant with many woody branches', 'They planted shrubs along the side of the house.'),
    ('pedestrian', 'n.', '/pəˈdes.tri.ən/', 'a person walking along a street', 'The bridge has a separate lane for pedestrians.'),
    ('reflective', 'adj.', '/rɪˈflek.tɪv/', 'sending back light or heat from its surface', 'Cyclists wear reflective jackets at night.'),
    ('disadvantaged', 'adj.', '/ˌdɪs.ədˈvæn.tɪdʒd/', 'having less money and fewer opportunities than others', 'The program helps students from disadvantaged families.'),
    ('waterway', 'n.', '/ˈwɑː.t̬ɚ.weɪ/', 'a river or canal that boats can use', 'The old waterway was cleaned and turned into a park.'),
    ('thermometer', 'n.', '/θɚˈmɑː.mə.t̬ɚ/', 'an instrument that measures temperature', 'The thermometer on the balcony read 38 degrees.')], 'think': ['Which places in your city feel hottest in summer? Why do you think that is?', 'Would you rather live in a cooler place with fewer services, or a hotter one with more? Why?']}
COVER_HEADER = header(TOPIC, "Student Pack", PILL,
           "Advanced TOEFL lesson — speaking, vocabulary, reading, listening, grammar and writing.", fields=True)
COVER_SPEAK = "City council debate"
COVER_GRAM = "Hedging and concession"

# ── Cover page (Student Pack page 1) ─────────────────────────────────────────
COVER = {k: (v.replace(" °C", "&nbsp;°C") if isinstance(v, str) else v) for k, v in COVER.items()}
COVER["facts"] = [(t, x.replace(" °C", "&nbsp;°C"), src) for t, x, src in COVER["facts"]]
_LABEL = ('<div style="font-size:7pt;font-weight:bold;letter-spacing:1.6pt;color:#7a7a7a;'
          'text-transform:uppercase;margin:9pt 0 4pt">{}</div>')
_facts = "".join(
    f'<div class="note" style="margin:0;padding:6pt 9pt"><div class="nt">{t}</div>{x}</div>'
    for t, x, _ in COVER["facts"])
_words = "".join(
    f'<div style="page-break-inside:avoid;margin:0 0 5pt"><b>{w}</b> <span class="muted">({pos})</span> {d}'
    f'<div class="serif" style="font-style:italic;color:#7a7a7a;border-left:1.6pt solid #cfcfcf;'
    f'padding-left:6pt;margin-top:1pt">{e}</div></div>'
    for w, pos, _ipa, d, e in COVER["words"])
_map = ["Interview warm-up", "Topic vocabulary", "Academic reading", "Academic lecture", COVER_SPEAK, COVER_GRAM,
        "Academic Discussion post", "Homework"]
ws_cover = ws(
    COVER_HEADER,
    _LABEL.format("About the topic"),
    f'<p style="font-size:9.6pt;line-height:1.5;text-align:justify;margin:0">{COVER["about"]}</p>',
    _LABEL.format("Did you know?"),
    f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:6pt">{_facts}</div>',
    _LABEL.format("Words to know before you start"),
    f'<div style="columns:2;column-gap:16pt">{_words}</div>',
    _LABEL.format("Think about it"),
    nlist(COVER["think"], cls="tight"),
    _LABEL.format("In this lesson"),
    '<p class="muted" style="margin:0">' + " &nbsp;·&nbsp; ".join(
        f"<b>{i}</b> {t}" for i, t in enumerate(_map, 1)) + "</p>",
    first=True,
)

_cw = [f"<b>{w}</b> <span class='muted'>{ipa}</span>" for w, _pos, ipa, _d, _e in COVER["words"]]
_cd = [d for _w, _pos, _ipa, d, _e in COVER["words"]]
_ck = [[_cw[i], _cd[i], _cw[i + 4], _cd[i + 4]] for i in range(4)]
COVER_KEYCARD = kcard("C", "Cover page — word check and fact sources", tbl(
    ["Word", "Definition", "Word", "Definition"], _ck,
    widths=["23%", "27%", "23%", "27%"], cls="compact") + '<p style="margin:4pt 0 0;font-size:7pt;line-height:1.3"><b>Fact sources.</b> ' + " · ".join(
    f"<b>{t}</b>: {src}" for t, _x, src in COVER["facts"]) + "</p>").replace('<div class="kcard', '<div style="padding:5pt 8pt 4pt;margin:4pt 0 0" class="kcard', 1)
COVER_STEP = ("Cover check (1 min): students read the cover (page 1) before class. Read three or four definitions "
              "from card C (end of these steps) aloud; students call out the word.")


STUDENT = [ws_cover, ws1, ws2, ws_read, ws_readq, ws3, ws3q, ws4, ws5, ws6, ws7]

# ═════════════════════════════ TEACHER'S GUIDE ══════════════════════════════

overview = ws(
    header(TOPIC, "Teacher's Guide", "Teacher",
           "Lesson plan, answer keys and scripts for the Advanced TOEFL lesson pack.", outline=True),
    sec("i", "Lesson overview", "2h15"),
    tbl(["Item", "Detail"], [
        ["Level", "B2+ / C1"],
        ["Total time", "85 min + 15 min break + 50 min"],
        ["Topic", "Urban heat islands: why cities are hotter than the countryside, and what to do about it"],
        ["Skills", "Speaking, vocabulary, reading, listening, grammar, writing"],
        ["Grammar focus", "Hedging and concession in academic English"],
        ["TOEFL tasks practiced", "Take an Interview, Complete the Words, academic lecture listening, Build a "
         "Sentence, Academic Discussion, Listen and Repeat, Write an Email (homework)"],
        ["IELTS tasks practiced", f"Academic Reading: {READ_TYPES}. Listening: note completion"],
    ], widths=["24%", "76%"]),
    "<p><b>Aims.</b> By the end of the lesson, students can complete notes on a 4-minute lecture, "
    "summarize it in 60 seconds, use 10 topic words with correct collocations, and write a hedged, 100+ word "
    "academic discussion post in 10 minutes.</p>",
    "<p><b>Materials.</b> One student pack per student, the lecture audio (see Audio) or Script A to read "
    "aloud, a timer, and phones for optional self-recording.</p>",
    "<p><b>Prep (10 min).</b> Print one student pack per student, cut up the debate role cards (Worksheet 5), "
    "and test the audio on the classroom speakers.</p>",
    sec("ii", "Teacher plan", "8 stages"),
    "<p>Eight stages: five before the break (85 min) and three after (50 min). The reading and the lecture "
    "share the topic, so vocabulary and ideas recycle across all skills.</p>",
    tbl(["#", "Stage", "Time", "Skill", "Interaction", "Material"], [
        ["1", "Interview warm-up", "5 min", "Speaking", "Pairs", "Worksheet 1"],
        ["2", "Topic vocabulary", "15 min", "Vocabulary, reading", "Individual, then pairs", "Worksheet 2"],
        ["3", "Academic reading", "25 min", "Reading (IELTS)", "Individual, then whole class", "Worksheet 3"],
        ["4", "Academic lecture", "25 min", "Listening, note-taking", "Individual, then pairs", "Worksheet 4, audio"],
        ["5", "Summary + city council debate", "15 min", "Speaking", "Individual, then groups of 4–6", "Worksheet 5"],
        ["—", "Break", "15 min", "—", "—", "—"],
        ["6", "Hedging and concession", "20 min", "Grammar", "Pairs", "Worksheet 6"],
        ["7", "Academic Discussion post", "20 min", "Writing", "Individual, pairs, whole class", "Worksheet 7"],
        ["8", "Listen and Repeat + homework set-up", "10 min", "Pronunciation, writing", "Whole class",
         "Script C, Worksheet 8"],
    ], widths=["5%", "27%", "10%", "17%", "23%", "18%"]),
    first=True,
)

steps = ws(
    '<div class="block">Block 1 (85 min)</div>',
    stage("Stage 1 — Interview warm-up (5 min)", [
        COVER_STEP,
        'Put students in pairs, A and B. Tell them this mirrors the TOEFL "Take an Interview" task: no '
        "preparation time, about 45 seconds per answer.",
        'Pairs share the five questions on Worksheet 1: A answers 1, 3 and 5; B answers 2 and 4. Keep time and '
        'call "switch" every 45 seconds.',
        "After each answer, the speaker jots down a few key words in the space; the listener notes one strong "
        "phrase and one moment of hesitation.",
        "Feedback (1 min): ask two students for the strongest phrase they heard. Board useful language for later.",
    ]),
    stage("Stage 2 — Topic vocabulary (15 min)", [
        "Students match the 10 words to their definitions alone (5 min). Item 0 (<i>urban</i> — k) is the example.",
        "Pairs compare. Check answers, drill pronunciation of <i>albedo</i> /ælˈbiːdoʊ/, <i>impervious</i> "
        "/ɪmˈpɜːrviəs/, <i>exacerbate</i> /ɪɡˈzæsərbeɪt/ (3 min).",
        "Students complete the Part B paragraph with the words from Part A, alone (5 min). <i>Albedo</i> is used "
        "in the example.",
        "Quick check (2 min). Point out the clues that decide each gap: <i>can ___ the problem, making hot "
        "streets even hotter</i> (exacerbate, not mitigate).",
    ]),
    stage("Stage 3 — Academic reading (25 min)", READ_STAGE),
    stage("Stage 4 — Academic lecture (25 min)", [
        "Pre-listening (2 min): students write two ideas in Part A. Collect two or three guesses.",
        "First listening, gist (4 min): play the audio once. Students write the main idea in one sentence (Part B).",
        'Notes set-up (2 min): read the three "How to complete the notes" steps aloud and go through the '
        "example row. Students read the notes for 1 minute and predict the kind of word for each gap.",
        "Second listening, notes (6 min): play again. Students complete gaps 1–10 (Part C).",
        "Questions (7 min): students answer the 10 questions in Part D from their notes only. No third listening.",
        "Pair check (4 min): partners compare gaps 1–10 and check spelling, then Part D. Go through answers "
        "with the key, focusing on <i>why</i> distractors are wrong.",
    ]),
    stage("Stage 5 — Summary + city council debate (15 min)", [
        "60-second summary (3 min): 1 minute to plan from their notes and Part D answers, then students summarize the lecture to a "
        "partner, timed, and swap.",
        "Debate set-up (2 min): groups of up to six. Read the five \"How the debate works\" steps and the example pitch opening aloud. Hand out the role cards: five advocates (Trees, Cool roofs, "
        "Green roofs, Cool pavements, Cooling centers) and one Council Chair. With smaller groups, leave out "
        "Cool pavements first, then Cooling centers.",
        "Prep (2 min): advocates read their card and prepare a 1-minute pitch. The Chair prepares questions.",
        "Debate (7 min): each advocate pitches (1 min), then open discussion. The Chair must pick one option and "
        "justify the decision in 30 seconds.",
        "Feedback (1 min): each Chair announces the decision and the deciding reason.",
    ]),
    '<div class="block" style="margin-top:10pt;page-break-after:avoid">Break (15 min) · Block 2 (50 min)</div>',
    stage("Stage 6 — Hedging and concession (20 min)", [
        "Discovery (5 min): students underline the hedging and concession language in the six lecture extracts "
        "in Part A.",
        "Concept check (3 min): ask \"Is the professor sure? Why might a scientist avoid saying 'always'?\" Board "
        "the two categories: hedges (<i>tend to, probably, some studies suggest, can sometimes, largely</i>) and "
        "concession (<i>although, the downside is that, while it's true that</i>).",
        "Controlled practice (7 min): pairs rewrite the six overconfident claims in Part B.",
        "Build a Sentence (5 min): go through the three \"How to build a sentence\" steps and the example, then students reorder the five scrambled sentences in Part C, a direct copy of the "
        "TOEFL task format. Fastest pair writes answers on the board.",
    ]),
    stage("Stage 7 — Academic Discussion post (20 min)", [
        "Task intro (2 min): read the prompt aloud. Remind students that the TOEFL rewards a new idea, not a "
        "repeat of Maya's or Lucas's post.",
        "Timed writing (10 min): strict timer. Minimum 100 words, at least two hedges and one concession.",
        "Peer review (4 min): swap papers. Partners use the checklist and underline every hedge they find.",
        "Class upgrade (4 min): copy two anonymous sentences onto the board and improve them together. Then show "
        "the model answer from the key.",
    ]),
    stage("Stage 8 — Listen and Repeat + homework set-up (10 min)", [
        "Read the seven sentences in Script C aloud, one at a time (or play them). Students repeat exactly, "
        "chorally first, then two or three individuals per sentence (6 min). Sentences get longer, so watch for "
        "dropped words and stress.",
        "Homework set-up (4 min): go through the email task on Worksheet 8. Elicit one hot place in the "
        "students' own neighborhoods and which solution would suit it.",
    ]),
    "<p><b>Homework.</b> Worksheet 8, Write an Email (about 120 words).</p>",
    COVER_KEYCARD,
)

# ── Answer Key ──
key_2a = nlist([f"{w.split(' (')[0]} — {k}" for w, k in VOCAB])
key_2b = nlist(PARA_KEY) + ('<div class="why">4 vs 7: "making hot streets even hotter" signals <i>exacerbate</i>; '
                            '"how can cities ___ the effect?" signals <i>mitigate</i>.</div>')
frame_key = tbl(["#", "Answer", "What the professor says"],
                [[str(i), f"<b>{a}</b>", f"<i>…{c}…</i>"] for i, (a, c) in enumerate(LISTEN_KEY, 1)],
                widths=["6%", "18%", "76%"])
WHY_3D = [
    ("Main idea", "a and c are never discussed; d is too narrow and contradicts her conclusion."),
    ("Detail", "She says the gap is often largest at night, especially on calm, clear nights."),
    ("Detail", 'She defines impervious as "water can\'t soak into them"; low reflection (a) is albedo.'),
    ("Detail", "AC heat (a) is a separate cause, not the night-time reason; b and c are not mentioned."),
    ("Purpose", "Sweating is an analogy for evaporative cooling; workers (b) come later, in another section."),
    ("Detail", "Hotter city → more AC → more waste heat → hotter city. The other options are not described as a loop."),
    ("Detail (NOT)", "She names the elderly, outdoor workers and people without AC; children are not mentioned."),
    ("Inference", "Lower-income areas are hotter partly because of fewer trees, so more trees could reduce risk. "
                  "a, b and d are not stated."),
    ("Detail", "a is a drawback of reflective surfaces; b is trees; green roofs absorb rain, so d is wrong."),
    ("Attitude", "She says none is perfect on its own and most researchers argue for a combination."),
]
key_3d = tbl(["#", "Ans.", "Type", "Why the distractors are wrong"],
             [[str(i), f"<b>{a}</b>", t, w] for i, (a, (t, w)) in enumerate(zip(KEY_3D, WHY_3D), 1)],
             widths=["5%", "7%", "13%", "75%"])
key_5a = nlist(["<i>largely</i>", "<i>tend to</i>", "<i>probably</i>; <i>The downside is that</i> (concession)",
                "<i>Some studies suggest</i>; <i>can</i>", "<i>Although</i> (concession)", "<i>can sometimes</i>"])
key_5c = nlist([
    "Lower-income neighborhoods tend to be hotter.",
    "Some studies suggest that cool roofs can reduce indoor temperatures.",
    "Although green roofs are expensive, they absorb rainwater. (Also accept: Although they absorb rainwater, "
    "green roofs are expensive.)",
    "Tree planting is probably the most popular approach.",
    "The downside is that trees take years to grow.",
])
key_5b = nlist([
    "Planting trees can significantly reduce urban heat, although it is unlikely to solve the problem on its own.",
    "Cool roofs tend to reduce indoor temperatures, particularly in buildings without air conditioning.",
    "Lower-income neighborhoods are often hotter than wealthier ones, partly because they tend to have fewer trees.",
    "Green roofs may be too expensive for some cities, especially where older buildings would need to be retrofitted.",
    "Waste heat from air conditioning is likely to exacerbate urban heat islands, but it is only one of several causes.",
    "Some projections suggest that cities could become considerably hotter by 2050.",
])
model_post = (
    '<p class="serif">I think both Maya and Lucas make valid points, but I would argue that the real question is '
    "not only which strategy to choose, but where to use it. Research suggests that lower-income neighborhoods "
    "tend to be hotter, partly because they have less canopy cover. A citywide roof law would mostly affect new "
    "buildings, which are probably being built in wealthier areas. Admittedly, a roof requirement costs the city "
    "very little, since developers pay for it. However, if the goal is to protect vulnerable populations, it "
    "could be more cost-effective to plant trees and install cool roofs on existing homes in the hottest "
    "neighborhoods first. In my view, a targeted approach is likely to save more lives than a general rule that "
    "mainly benefits areas that are already relatively comfortable.</p>"
    '<div class="why">Why it scores well: a new idea (location and equity) instead of simply choosing Maya or '
    "Lucas; six hedges (<i>would argue, suggests, tend to, probably, could be, is likely to</i>); one concession "
    "(<i>Admittedly… However</i>); three lesson terms (<i>canopy cover, vulnerable populations, "
    "cost-effective</i>).</div>"
)
answer_key = ws(
    header(TOPIC, "Answer Key", "Answer Key",
           "Answers for Worksheets 2, 3, 4, 6 and 7. Worksheets 1, 5 and 8 are open tasks with no fixed answers.",
           outline=True),
    kgrid(kcard("2A", "Vocabulary — matching", key_2a), kcard("2B", "Vocabulary — paragraph", key_2b)),
    READ_KEYCARD,
    kcard("4B", "Listening — main idea (sample)",
          "<p style='margin:0'>Cities are warmer than surrounding rural areas because of dark surfaces, lack of "
          "vegetation and waste heat; this harms vulnerable people most, and no single solution is enough.</p>"),
    kcard("4C", "Listening — note completion", frame_key),
    kcard("4D", "Listening — questions", key_3d),
    kgrid(kcard("6A", "Hedging — discovery", key_5a), kcard("6C", "Build a Sentence", key_5c)),
    kcard("6B", "Hedging — rewrites (sample answers; accept any accurate hedge)", key_5b),
    kcard("7", "Model Academic Discussion post (about 130 words)", model_post),
)

# ── Scripts ──
LECTURE = [
    "Okay, let's get started. Today I want to talk about something many of you have probably felt without "
    "knowing its name: the urban heat island effect.",
    "So, what is it? Simply put, an urban heat island is a city area that is significantly warmer than the rural "
    "areas around it. On average, the difference may be just a few degrees. But here's the surprising part: the "
    "gap is often largest at night. On calm, clear nights, some cities have been measured at up to around ten "
    "degrees Celsius warmer than the nearby countryside.",
    "Why does this happen? There are three main causes. The first is surfaces. Cities are covered in asphalt, "
    "concrete, and dark roofs. These are what we call impervious surfaces, meaning water can't soak into them. "
    "Dark materials also have a low albedo, which means they reflect very little sunlight. Instead, they absorb "
    "heat during the day and release it slowly at night. That's largely why cities stay warm after sunset.",
    "The second cause is the lack of vegetation. In the countryside, plants cool the air through a process "
    "called evapotranspiration. Basically, they release water vapor, and that evaporation removes heat from the "
    "air, a bit like sweating does for us. Trees also provide shade. When you replace fields and forests with "
    "buildings, you lose both effects.",
    "The third cause is human activity itself. Cars, air conditioners, factories: they all release waste heat. "
    "And there's an ironic loop here. As cities get hotter, people use more air conditioning, which pumps more "
    "heat outside, which makes the city hotter still.",
    "Now, why should we care? Well, heat isn't just uncomfortable. In the United States, it's the leading "
    "weather-related cause of death. And it doesn't affect everyone equally. Studies in several cities have "
    "found that lower-income neighborhoods tend to be hotter than wealthier ones, partly because they have "
    "fewer trees. So urban heat disproportionately affects vulnerable populations: the elderly, outdoor workers, "
    "and people without air conditioning.",
    "So what can cities do? Let me mention three strategies. First, trees and parks. Increasing canopy cover is "
    "probably the most popular approach, and it brings other benefits too, like cleaner air. The downside is "
    "that trees take years to grow, and they need space and water.",
    "Second, cool roofs. That means painting roofs white or using reflective materials. This is relatively "
    "cheap and quick. Some studies suggest cool roofs can noticeably reduce indoor temperatures, especially in "
    "buildings without air conditioning.",
    "Third, green roofs: roofs covered with plants. Although green roofs cool buildings and absorb rainwater, "
    "they're more expensive to install and maintain. And older buildings may need to be retrofitted to support "
    "the extra weight.",
    "Now, I want to be careful here. None of these is a perfect solution on its own. Reflective surfaces can "
    "sometimes bounce heat onto pedestrians at street level, for example. So most researchers argue that cities "
    "need a combination of strategies, adapted to local conditions.",
    "For next class, I'd like you to think about your own city. Which of these strategies would be most "
    "cost-effective there, and why? We'll start with that discussion next time.",
]
REPEAT = [
    "Cities are getting hotter.",
    "Dark roofs absorb a lot of heat.",
    "Trees cool the air and provide shade.",
    "Lower-income neighborhoods tend to be hotter.",
    "Some studies suggest that cool roofs are cost-effective.",
    "Although green roofs are expensive, they help absorb rainwater.",
    "Most researchers argue that cities need a combination of strategies adapted to local conditions.",
]
scripts = ws(
    header(TOPIC, "Scripts", "Teacher",
           "Teacher-read scripts. If the audio fails, read Script A aloud at a natural pace; it runs about 4 minutes.",
           outline=True),
    sec("A", 'Lecture: "Urban Heat Islands"', "About 560 words"),
    '<p class="serif muted" style="font-style:italic">Professor (female), environmental science class.</p>',
    "".join(f'<p class="serif">{p}</p>' for p in LECTURE),
    '<div style="page-break-inside:avoid">',
    sec("B", "Model 60-second summary", "About 120 words"),
    '<p class="serif">The lecture was about urban heat islands, which are city areas that are warmer than the '
    "countryside around them, especially at night. The professor gave three causes. First, dark, impervious "
    "surfaces like asphalt absorb heat during the day and release it at night. Second, cities have fewer plants, "
    "so they lose the cooling effect of evapotranspiration and shade. Third, cars and air conditioners release "
    "waste heat. She explained that heat disproportionately affects vulnerable people, and that poorer "
    "neighborhoods tend to be hotter. Finally, she described three solutions: trees, cool roofs and green roofs. "
    "Each has advantages and drawbacks, so she concluded that cities probably need a combination of "
    "strategies.</p></div>",
    sec("C", "Listen and Repeat", "7 sentences"),
    "<p>Read each sentence once at natural speed. Students repeat it exactly.</p>",
    nlist(REPEAT, cls="tight"),
    sec("♪", "Audio", "Browser text-to-speech"),
    "<p>All audio plays through the browser's built-in text-to-speech, using the TTS player in the Claude chat "
    "where this pack was made.</p>",
    tbl(["Track", "Player button", "Length"], [
        ["Script A, full lecture", "Play from start", "About 4 min"],
        ['Script A, second half ("Now, why should we care?")', "Start at part 2", "About 2 min"],
        ["Script C, Listen and Repeat", "Play drill", "About 1.5 min with gaps"],
        ["Script C, one sentence again", "Repeat last sentence", "A few seconds"],
    ], widths=["52%", "24%", "24%"]),
    "<p><b>Settings.</b> Speed 0.95× suits advanced learners and is close to TOEFL lecture pace; raise it to "
    "1.05× for a challenge. Repeat gap 5 seconds; use 7–8 seconds for sentences 6 and 7.</p>",
    '<p><b>Best voices.</b> In Edge, pick a "Microsoft … Online (Natural)" US English voice. In Chrome, pick '
    '"Google US English". Test the voice on the classroom speakers before the lesson.</p>',
    "<p><b>In class.</b> Do not pause during the first two listenings in Stage 4, to match test conditions. "
    "Backup: in Edge, select Script A in the doc and right-click → Read aloud selection, or read it live.</p>",
)

TEACHER = [overview, steps, answer_key, scripts]

if __name__ == "__main__":
    out = ROOT / "advanced"
    build(STUDENT, out / f"{SLUG}_Student_Pack.pdf", LEVEL, TOPIC)
    build(TEACHER, out / f"{SLUG}_Teacher_Guide.pdf", LEVEL, TOPIC)
    print("built", out)
