"""Animal Migration — how do animals find their way across thousands of kilometers? — Advanced (B2+/C1) TOEFL lesson.

Builds:
  advanced/Animal_Migration_Student_Pack.pdf
  advanced/Animal_Migration_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/animal_migration.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lesson_kit import (header, sec, part, L, kcard, nlist, stage, build,
                        ws, ex, wordbox, tbl, note, kgrid, pair)

LEVEL, PILL = "Advanced", "B2+ / C1"

# ═════════════════════════════ LESSON CONTENT ═══════════════════════════════

SLUG = "Animal_Migration"
TOPIC = FOOT_TOPIC = "Animal Migration"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — how do animals find their way across thousands of kilometers?"

INTERVIEW = [
    "Have you ever moved to a new city or country? How did you find your way around at first?",
    "Are you good at finding your way without a map or phone? Why do you think that is?",
    "Some people say cities should turn off bright lights at night to protect animals. Do you agree? Why?",
    "Describe an animal you find fascinating. What makes it special?",
    "Should new highways be allowed through forests and other natural areas? Why or why not?",
]
SHORT_QS = "1, 3 and 5"

VOCAB = [
    ("navigate", "c"), ("instinct", "h"), ("breed", "a"), ("route", "f"), ("disorient", "j"), ("hibernate", "e"),
    ("detect", "b"), ("corridor", "i"), ("seasonal", "d"), ("stopover", "g"),
]
DEFS = {
    "a": "to produce young animals",
    "b": "to notice something that is difficult to see, hear or smell",
    "c": "to find the right way to travel from one place to another",
    "d": "happening at a particular time of year",
    "e": "to spend the winter in a deep sleep",
    "f": "the way you go from one place to another",
    "g": "a short stay at a place during a long journey",
    "h": "a natural ability or behavior that is not learned",
    "i": "a strip of land that animals use to move safely between areas",
    "j": "to make someone or something lose their sense of direction",
}
EX0 = ("flock", "a group of birds that fly together")
BOX = ["navigate", "instinct", "breed", "route", "disorient", "hibernate", "detect", "corridor", "seasonal",
       "stopover"]
STRUCK = "hibernate"
EX2B = "Example: Instead of migrating, some bears <b>hibernate</b> through the winter."
PARA = (
    "Every year, billions of animals make {1} journeys between their summer and winter homes. Many birds fly north to "
    "{2}, because long summer days provide plenty of food for their young. Young birds often travel alone, yet they "
    "know which {3} to take; scientists believe this knowledge is partly {4}, not learned. To {5} across oceans, some "
    "species can {6} the Earth's magnetic field. During long flights, birds need a {7}, a place where they can rest "
    "and feed for a few days. Bright city lights can {8} birds that fly at night, causing them to crash into "
    "buildings. On land, a wildlife {9}, such as a bridge over a highway, helps animals cross safely."
)
PARA_KEY = ["seasonal", "breed", "route", "instinct", "navigate", "detect", "stopover", "disorient", "corridor"]
KEY2B_WHY = ("7 vs 9: a <i>stopover</i> is a place to rest during a journey; a wildlife <i>corridor</i> is a safe "
             "path across land. 4: <i>instinct</i> is the opposite of <i>learned</i>.")
PRON = ("<i>navigate</i> /ˈnævəˌɡeɪt/, <i>disorient</i> /dɪsˈɔriˌɛnt/, <i>instinct</i> /ˈɪnstɪŋkt/, "
        "<i>hibernate</i> /ˈhaɪbərˌneɪt/")
CLUE = ("Point out the clues that decide each gap: <i>make ___ journeys between summer and winter homes</i> needs an "
        "adjective (seasonal); <i>which ___ to take</i> needs a noun (route).")

PRE_Q = "Before you listen. How do you think birds find their way during long migrations? Write two ideas."
NOTE_ORDER = ("The lecture follows the order of the rows below: first a definition, then record holders, monarch "
              "butterflies, three ways of navigating, threats, a solution and the conclusion.")
PRONOUN = "she"
EX_ROW = ("Example:<br>Definition", "regular seasonal journey, there and back", "for food, breeding or a better "
          "climate")
FRAME_ROWS = ["Record holders", "Monarch butterflies", "Navigation 1: sun and stars", "Navigation 2: magnetic field",
              "Navigation 3: smell", "Threats", "Solution: wildlife crossings", "Professor's conclusion"]
QS = [
    ("What is the lecture mainly about?",
     ["Why some animals hibernate instead of migrating",
      "How animals migrate, how they navigate, and the threats they face",
      "The life cycle of the monarch butterfly",
      "How highways are designed"]),
    ("About how far can an Arctic tern fly in one year?",
     ["Four thousand kilometers", "Eleven thousand kilometers", "Seventy thousand kilometers",
      "The distance to the moon"]),
    ("What is remarkable about the bar-tailed godwit?",
     ["It flies more than eleven thousand kilometers without stopping.",
      "It is the largest migrating bird.",
      "It migrates only at night.",
      "It follows the monarch butterflies."]),
    ("What does the professor say is remarkable about monarch butterflies?",
     ["They fly faster than birds.",
      "No single butterfly makes the whole round trip.",
      "They spend the winter in Canada.",
      "They eat only fruit."]),
    ("Why does the professor mention Stephen Emlen's planetarium experiment?",
     ["To show that birds can be trained like pets",
      "To criticize experiments on animals",
      "To explain how planetariums work",
      "To show that night-flying birds use the stars to navigate"]),
    ("What can be inferred about sea turtles?",
     ["They may remember a beach's magnetic signature for decades.",
      "They lay their eggs on a different beach each time.",
      "They navigate mainly by smell.",
      "They never return to the place where they hatched."]),
    ("What happened to salmon whose sense of smell was blocked?",
     ["They swam faster.", "They used the stars instead.", "They could no longer find their home stream.",
      "They stopped migrating completely."]),
    ("Why is the loss of wetlands a problem for migrating birds?",
     ["Wetlands are where birds learn to fly.",
      "Birds lose places where they rest and feed.",
      "Wetlands block city lights.",
      "Birds use wetlands to detect magnetic fields."]),
    ("What happened after wildlife crossings were built in Banff?",
     ["Traffic on the highway increased.",
      "Animals stopped using the area.",
      "The highway was closed.",
      "Collisions with large animals fell by more than eighty percent."]),
    ("What is the professor's main conclusion?",
     ["Migration is learned entirely from parents.",
      "Cities should ban all lights at night.",
      "Protecting migratory animals means protecting their entire route.",
      "Most migratory species will soon disappear."]),
]
KEY_3D = ["b", "c", "a", "b", "d", "a", "c", "b", "d", "c"]
WHY_3D = [
    ("Main idea", "a and d are not discussed; monarchs (c) are only one example."),
    ("Detail", "About 70,000 km a year; the moon comparison (d) is for a whole lifetime."),
    ("Detail", "It flies nonstop from Alaska to New Zealand, more than 11,000 km."),
    ("Detail", "The journey north takes three or four generations."),
    ("Purpose", "Indigo buntings in a planetarium learned to orient themselves by the stars."),
    ("Inference", "Females return to the beach where they hatched, sometimes decades later."),
    ("Detail", "In 1950s experiments, salmon with blocked smell couldn't find their home stream."),
    ("Detail", "Birds lose the stopovers where they rest and feed."),
    ("Detail", "Collisions with large animals fell by more than 80%."),
    ("Main idea", '"Protecting them means protecting the entire route."'),
]
MAIN_IDEA = ("Migrating animals use instinct and several senses (the sun, the stars, the magnetic field and smell) to "
             "travel huge distances, but they need protection along their entire route.")
FRAME_KEY = [
    ["Record holders", "Incredible distances", "Arctic tern ~70,000 km/yr; godwit: Alaska → NZ nonstop, 11,000+ km"],
    ["Monarch butterflies", "A multi-generation journey", "Up to 4,000 km to central Mexico; 3–4 generations to go "
     "north; milkweed loss"],
    ["Navigation 1: sun and stars", "The sky as a compass", "Sun by day; stars at night: Emlen, 1960s, indigo "
     "buntings in a planetarium"],
    ["Navigation 2: magnetic field", "Animals sense the field", "Birds, turtles, insects; sea turtles return to their "
     "birth beach"],
    ["Navigation 3: smell", "Smell leads salmon home", "1950s experiments: blocked smell → couldn't find home stream"],
    ["Threats", "Modern obstacles", "Wetlands lost (stopovers); city lights → building collisions; roads"],
    ["Solution: wildlife crossings", "Crossings work", "Banff, Canada: bridges + tunnels; collisions ↓ 80%+; lights "
     "off in migration season"],
    ["Conclusion", "Protect the whole route", "Instinct + senses; a chain of places: if one link breaks, the journey "
     "fails"],
]

SPEAK_TITLE = "Wildlife agency meeting"
SUMMARY_COVER = ("what migration is, one record holder, two ways animals navigate, one threat, and the professor's "
                 "conclusion.")
HOW_TITLE = "How the meeting works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Specialists:</b> read your card and plan a 1-minute pitch (4 min). <b>Director:</b> plan your questions.",
    "Each specialist pitches for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the Director asks hard questions and specialists respond to each other.",
    "The Director funds ONE project and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: The construction of <b>a bridge over the highway</b> would lead to <b>a dramatic "
            "reduction in collisions</b>, as it did in Banff.")
SITUATION = ("A highway cuts through a forest where deer, bears and turtles are killed by traffic every year. The "
             "wildlife agency has money for only ONE project this year.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Specialist", "A bridge over the highway",
     "deer and bears prefer wide bridges, and crossings like this cut collisions by over 80% in Banff.",
     "it costs $8 million and will take three years to build."),
    ("Specialist", "Turtle tunnels near the lake",
     "hundreds of turtles are killed each spring on their way to lay eggs; tunnels are cheap and quick to build.",
     "they help only small animals, and large animals keep crashing into cars."),
    ("Specialist", "Lower speed limit and signs",
     "it costs almost nothing and can start next month; slower drivers have more time to stop.",
     "drivers often ignore signs, and the police can't check the whole road."),
    ("Specialist", "Fences along the forest",
     "fences keep animals off the road immediately, which protects drivers too.",
     "fences block migration routes, so animal populations are cut off from each other."),
    ("Specialist", "Protect a stopover wetland",
     "buying the wetland protects thousands of birds that rest there during migration.",
     "it doesn't prevent a single collision on the road."),
]
CHAIR = ("Chair", "Agency Director",
         "give each specialist 1 minute, then ask hard questions: How many animals will this save? How soon? What "
         "happens to drivers?",
         "At the end, fund ONE project and explain your decision in 30 seconds.")
USEFUL = ("The construction of… would lead to… / The main benefit is… / The loss of… / I take your point, but… / "
          "In terms of cost, …")
STAGE4 = [
    'Meeting set-up (3 min): groups of up to six. Read the five "How the meeting works" steps and the example opening '
    "aloud. Hand out the role cards: five specialists (Bridge, Turtle tunnels, Speed limit, Fences, Stopover "
    "wetland) and one Agency Director. With smaller groups, leave out the Fences first, then the Stopover wetland.",
    "Prep (4 min): specialists read their card and prepare a 1-minute pitch. The Director prepares questions.",
    "Meeting (8 min): each specialist pitches (1 min), then open discussion. The Director must fund one project and "
    "justify the decision in 30 seconds.",
    "Feedback (2 min): each Director announces the decision and the deciding reason.",
]

GRAM_TITLE = "Nominalization"
GRAM_SHORT = "Nominalization"
DISC_PROMPT = "Discovery. Underline the nouns that come from verbs or adjectives. Write the original word."
DISC_EX = "Example: The <b>movement</b> (move) of the herds follows the rain."
DISCOVERY = [
    "The arrival of spring triggers the departure of millions of birds from their winter homes in the south.",
    "Their survival depends on the availability of food along the route.",
    "The destruction of milkweed, the only plant monarch caterpillars eat, has contributed to their decline.",
    "Scientists have found growing evidence of animals' sensitivity to the Earth's magnetic field.",
    "The disappearance of wetlands has made the journey far more difficult.",
    "The construction of wildlife crossings led to a dramatic reduction in collisions with large animals.",
]
GT_HEAD = ["Change", "Example"]
GT_ROWS = [
    ["verb → <b>-tion / -sion</b>", "migrate → <b>migration</b>; decide → <b>decision</b>"],
    ["verb → <b>-al / -ure</b>", "arrive → <b>arrival</b>; depart → <b>departure</b>"],
    ["verb → <b>-ance / -ence / -ment</b>", "disappear → <b>disappearance</b>; move → <b>movement</b>"],
    ["adjective → <b>-ity / -ness</b>", "available → <b>availability</b>; aware → <b>awareness</b>"],
    ["Pattern", "<b>the</b> + noun + <b>of</b> + noun: <i>the arrival <b>of</b> spring</i>"],
]
PARTB_PROMPT = "Rewrite each sentence in a more academic style, using the noun form of the underlined word."
PARTB_EX = ("Example: The birds <u>depart</u> in October. → <b>The departure of the birds takes place in "
            "October.</b>")
PARTB = [
    "Wetlands are <u>disappearing</u>, and this threatens many birds.",
    "Because the forest was <u>destroyed</u>, the monarchs lost their winter home.",
    "If food is <u>available</u>, more chicks survive.",
    "Scientists <u>discovered</u> that birds can sense magnetic fields, and this changed biology.",
    "The city <u>built</u> a bridge for animals, and collisions <u>fell</u> sharply.",
    "People are more <u>aware</u> of light pollution now.",
]
BUILD_EX = ("Example: of the birds / the departure / in October / takes place → <b>The departure of the birds takes "
            "place in October.</b>")
BUILD = [
    "the arrival / of spring / triggers / migration",
    "depends on / their survival / the availability / of food",
    "the destruction / of habitat / threatens / many species",
    "led to / the construction / of crossings / a reduction in collisions",
    "growing / there is / of their magnetic sense / evidence",
]
KEY_5A = [
    "<i>arrival</i> (arrive), <i>departure</i> (depart)",
    "<i>survival</i> (survive), <i>availability</i> (available)",
    "<i>destruction</i> (destroy), <i>decline</i> (decline)",
    "<i>evidence</i> (evident), <i>sensitivity</i> (sensitive)",
    "<i>disappearance</i> (disappear)",
    "<i>construction</i> (construct), <i>reduction</i> (reduce)",
]
KEY_5B = [
    "The disappearance of wetlands threatens many birds.",
    "The destruction of the forest caused the monarchs to lose their winter home.",
    "The availability of food increases the survival of chicks. / The availability of food means more chicks survive.",
    "The discovery that birds can sense magnetic fields changed biology.",
    "The construction of a bridge for animals led to a sharp fall in collisions.",
    "There is now greater awareness of light pollution.",
]
KEY_5C = [
    "The arrival of spring triggers migration.",
    "Their survival depends on the availability of food.",
    "The destruction of habitat threatens many species.",
    "The construction of crossings led to a reduction in collisions.",
    "There is growing evidence of their magnetic sense.",
]
STAGE5 = [
    "Discovery (5 min): students underline the nominalizations in the six lecture extracts in Part A and write the "
    "verb or adjective each one comes from.",
    "Concept check (3 min): write <i>Wetlands disappeared, so birds struggled</i> and <i>The disappearance of wetlands "
    'caused difficulties for birds</i>. Ask "Which sounds more academic? Why?" (The information is packed into noun '
    "phrases, and the sentence focuses on things, not actions.) Go through the suffixes in the table and the pattern "
    "<i>the + noun + of + noun</i>. Warn students not to overdo it: one or two per sentence is enough.",
    "Controlled practice (7 min): pairs rewrite the six sentences in Part B, using the noun form of the underlined "
    "word.",
]

PROF = ("Professor Osei",
        "Many cities are full of bright lights at night: office towers, advertising screens and sports stadiums. "
        "Researchers say this light disorients migrating birds, and millions die each year after hitting buildings. "
        "Some cities now require buildings to switch off decorative lights during migration seasons. Should this be a "
        "law, even if it costs businesses money? Why or why not?")
POST1 = ("Isabel",
         "Yes. The cost is small, because the lights are off only at night for a few weeks a year, and it saves "
         "millions of birds. Businesses should accept a little inconvenience to protect nature.")
POST2 = ("Marcus",
         "I'm not sure a law is needed. Many companies would switch off their lights voluntarily if someone asked "
         "them. Forcing businesses creates resentment and extra paperwork for city governments.")
MODEL_POST = (
    "Isabel and Marcus both make reasonable points, but I think the discussion misses the question of public safety. "
    "A reduction in street lighting could make some neighborhoods less safe at night. However, the lights that "
    "disorient birds are mostly decorative lights on tall buildings, not streetlights. So a law should apply only to "
    "building tops and empty offices, and only during the seasonal peaks of migration. The introduction of such a "
    "narrow rule would have almost no impact on public safety or on most businesses. Admittedly, a voluntary program "
    "might work in some cities. Yet without a law, there is no guarantee that everyone will take part, and the "
    "survival of millions of birds is too important to leave to chance."
)
MODEL_WHY = ("Why it scores well: a new idea (public safety, so a narrow law) instead of simply choosing Isabel or "
             "Marcus; six nominalizations (<i>safety, reduction, introduction, impact, guarantee, survival</i>); a "
             "concession (<i>Admittedly… Yet</i>); lesson terms (<i>disorient, seasonal</i>).")

EMAIL = ("A new highway is planned near your town. It will cut through a forest where deer and turtles live. Write an "
         "email to the city planning office. In your email:",
         ["explain why the forest matters to you or your community",
          "describe one danger the highway could create for animals",
          "suggest one way to reduce that danger"],
         "City Planning Office")

TOPIC_ROW = ("Animal migration: how do animals find their way across thousands of kilometers, and what threatens "
             "their journeys?")
GRAMMAR_ROW = ("Nominalization for academic style: verb or adjective → noun (<i>arrive → arrival, reduce → reduction, "
               "available → availability</i>); <i>the + noun + of + noun</i>")
AIMS = ("By the end of the lesson, students can take structured notes on a 4-minute biology lecture, summarize it in "
        "60 seconds, use 10 topic words with correct collocations, write in a more academic style by turning verbs "
        "and adjectives into nouns, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the stress shift in <i>available → availability</i> and <i>construct → construction</i>"
HW_SETUP = ("Elicit formal language for opening an email to an organization (<i>I am writing regarding…</i>) and one "
            "way to protect animals near roads.")

LECTURE_TITLE = "Finding the Way Home"
SPEAKER = "Professor (female), introductory biology class."
LECTURE_START = "Good morning, everyone."
SECOND_HALF = ("smell, threats and solutions", "The third tool is smell.")
LECTURE = [
    "Good morning, everyone. Every year, billions of animals make journeys that would exhaust any human athlete. "
    "Today's topic is migration: a regular, seasonal journey between two areas, usually there and back, in search of "
    "food, a place to breed or a better climate. The arrival of spring triggers the departure of millions of birds "
    "from their winter homes in the south.",
    "Let's start with the record holders. The Arctic tern, a small seabird, flies from the Arctic to Antarctica and "
    "back every year. Tracking studies show that a single bird can cover around seventy thousand kilometers a year. "
    "Over a thirty-year life, that's like flying to the moon and back about three times. Then there's the bar-tailed "
    "godwit, which flies nonstop from Alaska to New Zealand, more than eleven thousand kilometers, in a little over a "
    "week, without eating or resting.",
    "Insects migrate too. Monarch butterflies in eastern North America fly up to four thousand kilometers to spend "
    "the winter in the mountains of central Mexico. What's remarkable is that no single butterfly makes the round "
    "trip. The journey north takes three or four generations, yet their great-grandchildren find their way back to "
    "the same forests. Their survival depends on the availability of food along the route. The destruction of "
    "milkweed, the only plant monarch caterpillars eat, has contributed to their decline.",
    "So how do animals find their way? Scientists believe they use several tools, a bit like a pilot with backup "
    "instruments. The first is the sky. Many birds use the sun as a compass, adjusting for its movement during the "
    "day. Night-flying birds use the stars. In the 1960s, the biologist Stephen Emlen placed young birds called "
    "indigo buntings in a planetarium and showed that they learned to orient themselves by the stars.",
    "The second tool is the Earth's magnetic field. Scientists have found growing evidence of animals' sensitivity to "
    "the Earth's magnetic field. Sea turtles are a good example. Females return to lay their eggs on the beach where "
    "they hatched, sometimes decades later, and researchers think they recognize its unique magnetic signature.",
    "The third tool is smell. Salmon hatch in rivers, swim out to the ocean, and years later return to the exact "
    "stream where they were born. Experiments in the 1950s showed that salmon whose sense of smell was blocked could "
    "no longer find their home stream.",
    "Unfortunately, these ancient journeys now face modern problems. The disappearance of wetlands has made the "
    "journey far more difficult. Birds lose the stopovers where they rest and feed. Bright city lights disorient "
    "birds that migrate at night; in the United States alone, hundreds of millions of birds are estimated to die "
    "each year after hitting buildings. And roads cut across the routes of deer, elk and other land animals.",
    "There are solutions. In Banff National Park, in Canada, engineers built bridges and tunnels for wildlife over and "
    "under the main highway. The construction of wildlife crossings led to a dramatic reduction in collisions with "
    "large animals. The drop was more than eighty percent. Some cities now also switch off decorative lights during "
    "peak migration seasons.",
    "So what's the takeaway? Migration combines instinct with remarkable senses that we're only beginning to "
    "understand. But migratory animals depend on a chain of places, and if one link breaks, the whole journey fails. "
    "Protecting them means protecting the entire route, not just the start and the end.",
]
SUMMARY_MODEL = (
    "The lecture was about animal migration, a regular, seasonal journey between two areas. Some animals travel "
    "incredible distances: an Arctic tern can fly about seventy thousand kilometers a year, and monarch butterflies "
    "take several generations to complete one round trip. The professor explained three ways animals navigate: by "
    "the sun and stars; by the Earth's magnetic field, which sea turtles seem to use to find their birth beach; and "
    "by smell, which salmon use to find their home stream. Migration is now threatened by the disappearance of "
    "wetlands, bright city lights and roads, but wildlife crossings in Banff reduced collisions by more than eighty "
    "percent. She concluded that we need to protect animals' entire route."
)
REPEAT = [
    "Spring triggers migration.",
    "The tern flies from pole to pole.",
    "Monarchs need milkweed to survive.",
    "Night-flying birds use the stars to find their way.",
    "Salmon return to the exact stream where they were born.",
    "The construction of wildlife crossings led to a dramatic reduction in collisions.",
    "Protecting migratory animals means protecting the entire route, not just the start and the end.",
]

# ═════════════════════════════ STUDENT PACK ═════════════════════════════════

G = '<b>{}.</b> _____________'
para = PARA
for i in range(1, 10):
    para = para.replace("{%d}" % i, G.format(i))


def mc(q, opts):
    o = "<br>".join(f"{l}. {t}" for l, t in zip("abcd", opts))
    return f'{q}<div class="opts">{o}</div>'


def bullets(items):
    return '<ul style="margin:2pt 0 0;padding-left:14pt">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# 1 — Interview warm-up
ws1 = ws(
    header(TOPIC, "Student Pack", PILL, LEDE, fields=True),
    sec(1, "Interview warm-up", "Speaking · Pairs"),
    "<p>Answer each question for about 45 seconds. No preparation time. After speaking, write a few key "
    "words or a short answer in the space.</p>",
    nlist([q + L(3) for q in INTERVIEW]),
    '<p style="margin-top:8pt"><b>While your partner speaks, write:</b></p>',
    "<p>One strong phrase they used:</p>", L(1),
    "<p>One moment they hesitated or repeated themselves:</p>", L(1),
    first=True,
)

# 2 — Topic vocabulary
ws2 = ws(
    sec(2, "Topic vocabulary", "Vocabulary · Reading"),
    part("A", "Match each word (1–10) to its definition (a–j). Number 0 is an example."),
    ex(f"Example: 0. {EX0[0]} → <b>k</b> ({EX0[1]})"),
    pair(tbl(["#", "Word", "Answer"], [[f"{i}.", w, ""] for i, (w, _) in enumerate(VOCAB, 1)],
             cls="tall", widths=["14%", "62%", "24%"], numcol=True),
         tbl(["", "Definition"], [[k, v] for k, v in DEFS.items()]
             + [[("k", "ex"), (EX0[1], "ex")]],
             cls="tall", widths=["12%", "88%"], numcol=True)),
    part("B", "Complete the paragraph with the words from Part A."),
    wordbox(BOX, struck={STRUCK}),
    ex(EX2B),
    f'<p style="text-align:justify;line-height:2.35">{para}</p>',
)

# 3 — Academic lecture (notes) + questions
ws3 = ws(
    sec(3, "Academic lecture", "Listening · Note-taking"),
    part("A", PRE_Q),
    nlist([L(1), L(1)]),
    part("B", "First listening. Write the main idea of the lecture in one sentence."),
    L(2),
    part("C", "Second listening. Complete the note frame."),
    note("How to take notes", [
        NOTE_ORDER,
        "In <b>Claim</b>, write the professor's main point for that section in 2–5 words.",
        f"In <b>Evidence / example</b>, write one fact, name, number or example {PRONOUN} gives to support it.",
        "Write notes, not sentences. Abbreviations and symbols (↑, ↓, →, =, ~) are fine.",
    ]),
    tbl(["Section", "Claim", "Evidence / example"],
        [[(EX_ROW[0], "ex"), (EX_ROW[1], "ex"), (EX_ROW[2], "ex")]] + [[r, "", ""] for r in FRAME_ROWS],
        cls="tall frame", widths=["22%", "31%", "47%"]),
)
ws3q = ws(
    sec(3, "Academic lecture — questions", "Listening"),
    part("D", "Use your notes only. Circle the best answer (a, b, c or d)."),
    nlist([mc(q, o) for q, o in QS], cls="two"),
)

# 4 — Summary + group speaking task
cards_html = "".join(
    f'<div class="card"><div class="role">{r.upper()}</div><div class="cn">{n}</div>'
    f"<p><b>{CARD_LABELS[0]}:</b> {s}</p><p><b>{CARD_LABELS[1]}:</b> {c}</p></div>"
    for r, n, s, c in CARDS
) + (f'<div class="card solid"><div class="role">{CHAIR[0].upper()}</div><div class="cn">{CHAIR[1]}</div>'
     f"<p><b>Your job:</b> {CHAIR[2]}</p><p>{CHAIR[3]}</p></div>")
ws4 = ws(
    sec(4, SPEAK_TITLE, "Speaking · Groups"),
    part("A", "60-second summary."),
    f"<p>Plan for 1 minute using your notes, then summarize the lecture to your partner. Cover: {SUMMARY_COVER}</p>",
    part("B", "Role cards."),
    note(HOW_TITLE, HOW_STEPS),
    ex(EX_PITCH),
    f'<div class="bar"><b>The situation.</b> {SITUATION}</div>',
    '<p class="muted small">✂ Cut along the dashed lines. One card per student.</p>',
    f'<div class="cards">{cards_html}</div>',
    '<div class="note" style="margin-top:8pt"><div class="nt small" style="letter-spacing:2pt">USEFUL LANGUAGE</div>'
    f'<span class="serif" style="font-style:italic">{USEFUL}</span></div>',
)

# 5 — Grammar
ws5 = ws(
    sec(5, GRAM_TITLE, "Grammar"),
    part("A", DISC_PROMPT),
    ex(DISC_EX),
    nlist(DISCOVERY, cls="tight"),
    tbl(GT_HEAD, GT_ROWS, cls="compact", widths=["50%", "50%"]),
    part("B", PARTB_PROMPT),
    globals().get("PARTB_DATA", ""),  # optional data table for Part B
    ex(PARTB_EX),
    # gap-fill items (PARTB_LINES = False) are answered in the gaps, so they need no extra line
    nlist([c + (L(1, short=True) if globals().get("PARTB_LINES", True) else "") for c in PARTB]),
    part("C", "Build a Sentence. Put the chunks in the correct order. Add punctuation."),
    note("How to build a sentence", [
        "Use every chunk once. Add no new words.",
        "Find the subject and main verb first, then place the other chunks.",
        "Start with a capital letter and end with a period.",
    ], inline=True),
    ex(BUILD_EX),
    nlist([b + L(1, short=True) for b in BUILD]),
)

# 6 — Academic Discussion post
ws6 = ws(
    sec(6, "Academic Discussion post", "Writing · 10 min"),
    "<p><b>Time: 10 minutes. Minimum: 100 words.</b> Use at least two structures from Worksheet 5 and two "
    "words from Worksheet 2.</p>",
    f'<div class="bar"><b>{PROF[0]}:</b> {PROF[1]}</div>',
    f'<div class="bar soft"><b>{POST1[0]}:</b> {POST1[1]}</div>',
    f'<div class="bar soft"><b>{POST2[0]}:</b> {POST2[1]}</div>',
    '<p style="margin-top:8pt"><b>Your response:</b></p>', L(13),
    part("✓", "Peer review checklist. Tick each box for your partner's post."),
    '<div class="checks"><div>' + "<br>".join("☐ " + c for c in [
        "States a clear position early",
        f"Adds a new idea, not a repeat of {POST1[0]} or {POST2[0]}",
        "Supports it with a reason and a specific example",
        "Uses at least two structures from Worksheet 5 (underline them)",
    ]) + "</div><div>" + "<br>".join("☐ " + c for c in [
        "Answers the other students' points, not only the professor",
        "Uses at least two words from Worksheet 2",
        "100 words or more",
    ]) + "</div></div>",
    '<p style="margin-top:8pt">One thing your partner did well:</p>', L(1),
    "<p>One thing to improve:</p>", L(1),
)

# 7 — Homework
ws7 = ws(
    sec(7, "Homework — Write an Email", "About 120 words"),
    f'<div class="bar">{EMAIL[0]}{bullets(EMAIL[1])}</div>',
    "<p>Use a polite, formal register, at least one structure from Worksheet 5 and two words from Worksheet 2.</p>",
    f'<p style="margin-top:6pt"><b>To:</b> <span class="inline-line">{EMAIL[2]}</span>'
    '&nbsp;&nbsp;&nbsp;&nbsp;<b>Subject:</b> <span class="inline-line" style="min-width:170pt">&nbsp;</span></p>',
    L(22),
)

STUDENT = [ws1, ws2, ws3, ws3q, ws4, ws5, ws6, ws7]

# ═════════════════════════════ TEACHER'S GUIDE ══════════════════════════════

overview = ws(
    header(TOPIC, GUIDE_KIND, "Teacher",
           "Lesson plan, answer keys and scripts for the Advanced TOEFL lesson pack.", outline=True),
    sec("i", "Lesson overview", "2h15"),
    tbl(["Item", "Detail"], [
        ["Level", "B2+ / C1"],
        ["Total time", "75 min + 15 min break + 60 min"],
        ["Topic", TOPIC_ROW],
        ["Skills", "Speaking, vocabulary, listening, grammar, writing"],
        ["Grammar focus", GRAMMAR_ROW],
        ["TOEFL tasks practiced", "Take an Interview, Complete the Words, academic lecture listening, Build a "
         "Sentence, Academic Discussion, Listen and Repeat, Write an Email (homework)"],
    ], widths=["24%", "76%"]),
    f"<p><b>Aims.</b> {AIMS}</p>",
    "<p><b>Materials.</b> One student pack per student, Script A to read aloud (or browser text-to-speech, see "
    "Audio), a timer, and phones for optional self-recording.</p>",
    f"<p><b>Prep (10 min).</b> Print one student pack per student, cut up the role cards (Worksheet 4), and "
    f"read Script A aloud once to rehearse the pace. {PREP_EXTRA}</p>",
    sec("ii", "Teacher plan", "7 stages"),
    "<p>Seven stages: four before the break (75 min) and three after (60 min). Every stage reuses the lecture "
    "content, so vocabulary and ideas recycle across all skills.</p>",
    tbl(["#", "Stage", "Time", "Skill", "Interaction", "Material"], [
        ["1", "Interview warm-up", "10 min", "Speaking", "Pairs", "Worksheet 1"],
        ["2", "Topic vocabulary", "15 min", "Vocabulary, reading", "Individual, then pairs", "Worksheet 2"],
        ["3", "Academic lecture", "25 min", "Listening, note-taking", "Individual, then pairs", "Worksheet 3, Script A"],
        ["4", f"Summary + {SPEAK_TITLE.lower()}", "25 min", "Speaking", "Individual, then groups of 4–6", "Worksheet 4"],
        ["—", "Break", "15 min", "—", "—", "—"],
        ["5", GRAM_TITLE, "20 min", "Grammar", "Pairs", "Worksheet 5"],
        ["6", "Academic Discussion post", "30 min", "Writing", "Individual, pairs, whole class", "Worksheet 6"],
        ["7", "Listen and Repeat + homework set-up", "10 min", "Pronunciation, writing", "Whole class",
         "Script C, Worksheet 7"],
    ], widths=["5%", "27%", "10%", "17%", "23%", "18%"]),
    first=True,
)

steps = ws(
    '<div class="block">Block 1 (75 min)</div>',
    stage("Stage 1 — Interview warm-up (10 min)", [
        'Put students in pairs, A and B. Tell them this mirrors the TOEFL "Take an Interview" task: no '
        "preparation time, about 45 seconds per answer.",
        'A asks B questions 1–5 on Worksheet 1, then they swap. Keep time and call "switch" every 45 seconds. '
        f"With a short class, use questions {SHORT_QS} only.",
        "After each answer, the speaker jots down a few key words in the space; the listener notes one strong "
        "phrase and one moment of hesitation.",
        "Feedback (2 min): ask two or three students for the strongest phrase they heard. Board useful language "
        "for later.",
    ]),
    stage("Stage 2 — Topic vocabulary (15 min)", [
        f"Students match the 10 words to their definitions alone (5 min). Item 0 (<i>{EX0[0]}</i> — k) is the example.",
        f"Pairs compare. Check answers, drill pronunciation of {PRON} (3 min).",
        f"Students complete the Part B paragraph with the words from Part A, alone (5 min). <i>{STRUCK}</i> is "
        "used in the example and struck out in the box.",
        f"Quick check (2 min). {CLUE}",
    ]),
    stage("Stage 3 — Academic lecture (25 min)", [
        "Pre-listening (2 min): students write two ideas in Part A. Collect two or three guesses.",
        "First listening, gist (4 min): read Script A aloud once (or play it). Students write the main idea in one "
        "sentence (Part B).",
        'Note-frame set-up (1 min): read the four "How to take notes" steps aloud and point to the example row '
        "so students see the length of a note.",
        "Second listening, notes (6 min): read or play it again. Students complete the note frame (Part C).",
        "Questions (7 min): students answer the 10 questions in Part D from their notes only. No third listening.",
        "Pair check (5 min): partners compare notes and find one point one of them missed. Go through answers "
        "with the key, focusing on <i>why</i> distractors are wrong.",
    ]),
    stage(f"Stage 4 — Summary + {SPEAK_TITLE.lower()} (25 min)", [
        "60-second summary (8 min): 1 minute to plan from notes, then students summarize the lecture to a "
        "partner, timed, and swap. If phones are allowed, they record themselves.",
    ] + STAGE4),
    # keep the Block 2 heading on the same page as Stage 5
    '<div style="page-break-inside:avoid">'
    '<div class="block" style="margin-top:10pt">Break (15 min) · Block 2 (60 min)</div>',
    stage(f"Stage 5 — {GRAM_TITLE} (20 min)", STAGE5 + [
        'Build a Sentence (5 min): go through the three "How to build a sentence" steps and the example, then '
        "students reorder the five scrambled sentences in Part C, a direct copy of the TOEFL task format. "
        "Fastest pair writes answers on the board.",
    ]),
    "</div>",
    stage("Stage 6 — Academic Discussion post (30 min)", [
        "Task intro (3 min): read the prompt aloud. Remind students that the TOEFL rewards a new idea, not a "
        f"repeat of {POST1[0]}'s or {POST2[0]}'s post.",
        "Timed writing (10 min): strict timer. Minimum 100 words, at least two Worksheet 5 structures and two "
        "Worksheet 2 words.",
        "Peer review (7 min): swap papers. Partners use the checklist and underline every Worksheet 5 structure "
        "they find.",
        "Class upgrade (10 min): copy two or three anonymous sentences onto the board and improve them together. "
        "Then show the model answer from the key.",
    ]),
    stage("Stage 7 — Listen and Repeat + homework set-up (10 min)", [
        "Read the seven sentences in Script C aloud, one at a time. Students repeat exactly, chorally first, then "
        f"two or three individuals per sentence (6 min). Sentences get longer, so watch for dropped words and {REPEAT_WATCH}.",
        f"Homework set-up (4 min): go through the email task on Worksheet 7. {HW_SETUP}",
    ]),
    "<p><b>Homework.</b> Worksheet 7, Write an Email (about 120 words).</p>",
)

# ── Answer Key ──
key_2a = nlist([f"{w.split(' (')[0]} — {k}" for w, k in VOCAB])
key_2b = nlist(PARA_KEY) + f'<div class="why">{KEY2B_WHY}</div>'
frame_key = tbl(["Section", "Claim", "Evidence / example"],
                [[f"{EX_ROW[0].replace('Example:<br>', '')} <i>(example)</i>", EX_ROW[1], EX_ROW[2]]] + FRAME_KEY,
                widths=["20%", "30%", "50%"])
key_3d = tbl(["#", "Ans.", "Type", "Why the distractors are wrong"],
             [[str(i), f"<b>{a}</b>", t, w] for i, (a, (t, w)) in enumerate(zip(KEY_3D, WHY_3D), 1)],
             widths=["5%", "7%", "13%", "75%"])
answer_key = ws(
    header(TOPIC, "Answer Key", "Answer Key",
           "Answers for Worksheets 2, 3, 5 and 6. Worksheets 1, 4 and 7 are open tasks with no fixed answers.",
           outline=True),
    kgrid(kcard("2A", "Vocabulary — matching", key_2a), kcard("2B", "Vocabulary — paragraph", key_2b)),
    kcard("3B", "Listening — main idea (sample)", f"<p style='margin:0'>{MAIN_IDEA}</p>"),
    kcard("3C", "Listening — note frame (sample)", frame_key),
    kcard("3D", "Listening — questions", key_3d),
    kgrid(kcard("5A", f"{GRAM_SHORT} — discovery", nlist(KEY_5A)), kcard("5C", "Build a Sentence", nlist(KEY_5C))),
    kcard("5B", f"{GRAM_SHORT} — sample answers (accept any accurate structure)", nlist(KEY_5B)),
    kcard("6", f"Model Academic Discussion post (about {len(MODEL_POST.split())} words)",
          f'<p class="serif">{MODEL_POST}</p><div class="why">{MODEL_WHY}</div>'),
)

# ── Scripts ──
scripts = ws(
    header(TOPIC, "Scripts", "Teacher",
           "Teacher-read scripts. Read Script A aloud at a natural pace; it runs about 4 minutes.", outline=True),
    sec("A", f'Lecture: "{LECTURE_TITLE}"', f"About {round(sum(len(p.split()) for p in LECTURE), -1)} words"),
    f'<p class="serif muted" style="font-style:italic">{SPEAKER}</p>',
    "".join(f'<p class="serif">{p}</p>' for p in LECTURE),
    '<div style="page-break-inside:avoid">',
    sec("B", "Model 60-second summary", f"About {round(len(SUMMARY_MODEL.split()), -1)} words"),
    f'<p class="serif">{SUMMARY_MODEL}</p></div>',
    sec("C", "Listen and Repeat", "7 sentences"),
    "<p>Read each sentence once at natural speed. Students repeat it exactly.</p>",
    nlist(REPEAT, cls="tight"),
    sec("♪", "Audio", "Teacher-read"),
    "<p>Read Script A and Script C aloud yourself: a live voice is easier to follow and lets you keep eye "
    "contact. If you prefer a recorded voice, play them through the browser's built-in text-to-speech.</p>",
    tbl(["Track", "Where it starts", "Length"], [
        ["Script A, full lecture", f'"{LECTURE_START}"', "About 4 min"],
        [f"Script A, second half ({SECOND_HALF[0]})", f'"{SECOND_HALF[1]}"', "About 2 min"],
        ["Script C, Listen and Repeat", "Sentence 1", "About 1.5 min with gaps"],
    ], widths=["46%", "34%", "20%"]),
    "<p><b>Pace.</b> Aim for TOEFL lecture pace, a little slower than conversation. Pause briefly at each "
    "paragraph break. In Script C, leave 5 seconds after each sentence, 7–8 seconds for sentences 6 and 7.</p>",
    '<p><b>Text-to-speech backup.</b> In Edge, select Script A and right-click → Read aloud selection, with a '
    '"Microsoft … Online (Natural)" US English voice at 0.95× speed. Test it on the classroom speakers first.</p>',
    "<p><b>In class.</b> Do not pause during the first two listenings in Stage 3, to match test conditions.</p>",
)

TEACHER = [overview, steps, answer_key, scripts]

if __name__ == "__main__":
    out = ROOT / "advanced"
    build(STUDENT, out / f"{SLUG}_Student_Pack.pdf", LEVEL, FOOT_TOPIC)
    build(TEACHER, out / f"{SLUG}_Teacher_Guide.pdf", LEVEL, FOOT_TOPIC)
    print("built", out)
