"""Coral Reef Bleaching — why are reefs turning white, and can they be saved? — Advanced (B2+/C1) TOEFL lesson.

Builds:
  advanced/Coral_Reef_Bleaching_Student_Pack.pdf
  advanced/Coral_Reef_Bleaching_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/coral_reef_bleaching.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lesson_kit import (header, sec, part, L, kcard, nlist, stage, build,
                        ws, ex, wordbox, tbl, note, kgrid, pair)

LEVEL, PILL = "Advanced", "B2+ / C1"

# ═════════════════════════════ LESSON CONTENT ═══════════════════════════════

SLUG = "Coral_Reef_Bleaching"
TOPIC = FOOT_TOPIC = "Coral Reef Bleaching"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — why are coral reefs turning white, and can they be saved?"

INTERVIEW = [
    "Have you ever visited the ocean or a reef? Describe the experience.",
    "What is the most serious environmental problem in your city or country? Why?",
    "Some people say tourists damage the natural places they visit. Do you agree? Give an example.",
    "Would you volunteer for an environmental project, such as cleaning a beach? Why or why not?",
    "Can individuals make a real difference to environmental problems, or only governments? Why?",
]
SHORT_QS = "1, 3 and 5"

VOCAB = [
    ("symbiotic (relationship)", "f"), ("expel", "a"), ("resilient", "h"), ("biodiversity", "c"),
    ("threshold", "j"), ("degrade", "e"), ("restore", "b"), ("habitat", "i"), ("erosion", "d"), ("marine", "g"),
]
DEFS = {
    "a": "to force something out",
    "b": "to bring something back to its earlier, good condition",
    "c": "the variety of plants and animals in an area",
    "d": "the gradual wearing away of land by water or wind",
    "e": "to damage something and make it worse in quality",
    "f": "in which two different living things help each other",
    "g": "connected with the sea",
    "h": "able to recover quickly after damage or difficulty",
    "i": "the natural home of a plant or animal",
    "j": "the level at which something starts to happen",
}
EX0 = ("polyp", "a small, soft sea animal with a tube-shaped body")
BOX = ["symbiotic", "expel", "resilient", "biodiversity", "threshold", "degrade", "restore", "habitat",
       "erosion", "marine"]
STRUCK = "marine"
EX2B = "Example: Sharks, turtles and whales are all <b>marine</b> animals."
PARA = (
    "Coral reefs cover less than one percent of the ocean floor, yet their {1} is extraordinary: they provide a "
    "{2} for about a quarter of all ocean species. Each coral lives in a {3} relationship with tiny algae that "
    "provide food in exchange for shelter. When the water rises above a certain temperature {4}, the coral begins "
    "to {5} the algae and turns white. Some reefs are surprisingly {6} and recover within months, but repeated "
    "heat waves can {7} a reef until little life is left. This matters on land too: healthy reefs reduce wave "
    "energy and protect coastlines from {8}. Around the world, volunteers are now working to {9} damaged reefs by "
    "planting young corals."
)
PARA_KEY = ["biodiversity", "habitat", "symbiotic", "threshold", "expel", "resilient", "degrade", "erosion",
            "restore"]
KEY2B_WHY = ('1 vs 2: "their ___ is extraordinary" describes variety (<i>biodiversity</i>); "provide a ___ for '
             'species" needs a home (<i>habitat</i>). 7 vs 9: <i>degrade</i> = make worse; <i>restore</i> = bring back.')
PRON = ("<i>symbiotic</i> /ˌsɪmbaɪˈɑtɪk/, <i>biodiversity</i> /ˌbaɪoʊdaɪˈvərsəti/, <i>threshold</i> /ˈθrɛʃhoʊld/, "
        "<i>resilient</i> /rɪˈzɪljənt/")
CLUE = ("Point out the clues that decide each gap: <i>a ___ relationship</i> needs an adjective (symbiotic); "
        "<i>protect coastlines from ___</i> needs a noun for gradual damage by water (erosion).")

PRE_Q = "Before you listen. Why do you think coral reefs are in danger? Write two ideas."
NOTE_ORDER = ("The lecture follows the order of the rows below: first why reefs matter, then the coral–algae "
              "partnership, bleaching, its cause, recovery, an example, two solutions and the conclusion.")
PRONOUN = "she"
EX_ROW = ("Example:<br>Why reefs matter", "huge biodiversity, small area",
          "under 1% of ocean floor; ~1/4 of marine species; ~97% less wave energy")
FRAME_ROWS = ["Coral + algae partnership", "What bleaching is", "Main cause", "Recovery or death",
              "Example: Great Barrier Reef", "Solution 1: coral nurseries", "Solution 2: heat-tolerant corals",
              "Professor's conclusion"]
QS = [
    ("What is the lecture mainly about?",
     ["How coral reefs formed millions of years ago",
      "Why coral reefs bleach and what can be done to help them",
      "The tourism industry on the Great Barrier Reef",
      "How to grow coral in a home aquarium"]),
    ("According to the professor, what is a coral?",
     ["A type of rock formed by algae", "A plant that grows in shallow water", "A colony of tiny animals",
      "A kind of seaweed"]),
    ("What do the algae provide for the coral?",
     ["Protection from predators", "A hard skeleton", "Shelter from strong waves",
      "Most of its energy and its color"]),
    ("Why does a bleached coral look white?",
     ["The heat changes the color of its skeleton.",
      "Without the algae, its tissue becomes transparent, so the skeleton shows.",
      "Salt builds up on its surface.",
      "Seaweed grows over it."]),
    ("What does the professor emphasize about a bleached coral?",
     ["It is not dead yet and can recover if the water cools in time.",
      "It dies within a few hours.",
      "It can never take in new algae.",
      "It is more resilient than a healthy coral."]),
    ("Why does the professor mention that reefs need ten to fifteen years to recover?",
     ["To show that restoration is too expensive",
      "To argue that bleaching is part of a natural cycle",
      "To show that heat waves now come too often for reefs to recover",
      "To explain why scientists began studying reefs"]),
    ("What happened on the Great Barrier Reef in 2016?",
     ["Mass bleaching was recorded there for the first time.",
      "About thirty percent of its shallow-water corals died.",
      "Tourists were banned from the northern section.",
      "The corals recovered fully within a year."]),
    ("According to the professor, what is the main drawback of coral gardening?",
     ["It cannot be done on a large enough scale.",
      "Local communities oppose it.",
      "The corals cannot be attached to reefs.",
      "It works only in Florida."]),
    ("What can be inferred about assisted evolution?",
     ["It has already saved the Great Barrier Reef.",
      "Most scientists completely oppose it.",
      "It is cheaper than coral gardening.",
      "It might produce reefs that survive future heat waves better."]),
    ("What is the professor's conclusion?",
     ["Coral gardening alone can save reefs.",
      "Bleaching is caused mainly by tourists.",
      "Restoration is useful, but reefs can only be saved by cutting emissions.",
      "Reefs will adapt to warmer water on their own."]),
]
KEY_3D = ["b", "c", "d", "b", "a", "c", "b", "a", "d", "c"]
WHY_3D = [
    ("Main idea", "a, c and d are never discussed; the lecture covers the causes and two solutions."),
    ("Detail", '"It looks like a rock or a plant, but it\'s actually an animal": a colony of polyps.'),
    ("Detail", "The algae supply up to 90% of the coral's energy and most of its color; the coral gives them shelter."),
    ("Detail", "The tissue becomes transparent and the white skeleton shows; the skeleton doesn't change color (a)."),
    ("Detail", '"A bleached coral is not dead. It\'s starving." It can recover if temperatures fall within weeks.'),
    ("Purpose", "She says the problem is that heat waves now come much more often than reefs can recover from."),
    ("Detail", "About 30% died in 2016; the first mass bleaching was in 1998 (a); c and d are not mentioned."),
    ("Detail", "Divers can restore a few hectares, but bleaching affects thousands of square kilometers."),
    ("Inference", "If it works, reefs could be more resilient; it is still early (a), and only some scientists worry (b)."),
    ("Main idea", "No amount of gardening will save reefs if temperatures keep rising."),
]
MAIN_IDEA = ("Reefs bleach mainly because of rising water temperatures; restoration methods like nurseries and "
             "heat-tolerant corals can help, but only cutting emissions can save them in the long run.")
FRAME_KEY = [
    ["Coral + algae partnership", "Symbiotic: shelter ↔ food", "Coral = colony of polyps; algae (zooxanthellae) "
     "give up to 90% of energy + color"],
    ["What bleaching is", "Coral expels algae → white", "Tissue transparent; white skeleton shows"],
    ["Main cause", "Heat", "~1 °C above normal summer max. for several weeks; pollution can add to it"],
    ["Recovery or death", "Bleached ≠ dead; starving", "Cools in weeks → recovers; too long → dies, seaweed; "
     "10–15 yrs to recover"],
    ["Example: Great Barrier Reef", "Repeated mass bleaching", "1998, 2002, 2016, 2017, 2020, 2022, 2024; 2016: ~30% "
     "of shallow corals died"],
    ["Solution 1: coral nurseries", "Works, but small scale", "Florida: 100,000s planted; a few hectares vs 1,000s of "
     "km²"],
    ["Solution 2: heat-tolerant corals", "Promising but experimental", "Assisted evolution; breed survivors; some "
     "worry about changing ecosystems"],
    ["Conclusion", "Restoration buys time", "Only real solution: cut greenhouse gas emissions"],
]

SPEAK_TITLE = "Funding panel"
SUMMARY_COVER = ("what coral is, what bleaching is and what causes it, the Great Barrier Reef example, one solution, "
                 "and the professor's conclusion.")
HOW_TITLE = "How the funding panel works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Project leaders:</b> read your card and plan a 1-minute pitch (4 min). <b>Director:</b> plan your questions.",
    "Each project leader pitches for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the Director asks hard questions and leaders respond to each other.",
    "The Director funds ONE project and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: Our project should be funded because <b>50,000 corals will be replanted in three "
            "years</b>. It has been shown that <b>nurseries work</b>, and the results can be seen quickly.")
SITUATION = ("An international foundation has $2 million to protect one coral reef region in the Caribbean. Five "
             "project leaders are pitching today, but the foundation can fund only ONE project.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Project leader", "Coral nursery and replanting",
     "volunteers will grow and replant 50,000 corals in three years; results are visible, and local divers get jobs.",
     "it restores only a small area, and replanted corals may bleach in the next heat wave."),
    ("Project leader", "Heat-tolerant coral lab",
     "breeding tougher corals could make whole reefs more resilient for decades to come.",
     "the method is experimental, and results may take ten years or more."),
    ("Project leader", "Clean water program",
     "cutting pollution from farms and towns helps reefs recover after bleaching and improves local health too.",
     "it does nothing about rising water temperatures, the main cause of bleaching."),
    ("Project leader", "Marine protected area",
     "banning fishing and anchors in key areas lets reefs and fish recover naturally, at a low cost.",
     "fishing families may lose income, and the rules are hard to enforce at sea."),
    ("Project leader", "Climate education campaign",
     "reaching millions of people could help reduce emissions, the real cause of bleaching.",
     "results are slow and hard to measure, and the reef needs help now."),
]
CHAIR = ("Chair", "Foundation Director",
         "give each leader 1 minute, then ask hard questions: How quickly will we see results? How will you measure "
         "success? What happens in the next heat wave?",
         "At the end, fund ONE project and explain your decision in 30 seconds.")
USEFUL = ("Our project would… / It has been shown that… / The main advantage is that… / That's true, but… / "
          "In the long run…")
STAGE4 = [
    'Panel set-up (3 min): groups of up to six. Read the five "How the funding panel works" steps and the example '
    "opening aloud. Hand out the role cards: five project leaders (Coral nursery, Heat-tolerant coral lab, Clean "
    "water program, Marine protected area, Climate education campaign) and one Foundation Director. With smaller "
    "groups, leave out the Climate education campaign first, then the Clean water program.",
    "Prep (4 min): leaders read their card and prepare a 1-minute pitch. The Director prepares questions.",
    "Panel (8 min): each leader pitches (1 min), then open discussion. The Director must fund one project and "
    "justify the decision in 30 seconds.",
    "Feedback (2 min): each Director announces the decision and the deciding reason.",
]

GRAM_TITLE = "The passive in academic writing"
GRAM_SHORT = "Passive"
DISC_PROMPT = "Discovery. Underline the passive verb in each sentence."
DISC_EX = "Example: Most reefs <b>are found</b> in warm, shallow water."
DISCOVERY = [
    "Coral reefs are often described as the rainforests of the sea.",
    "It is estimated that healthy reefs reduce the energy of waves by about ninety-seven percent.",
    "These algae are known as zooxanthellae.",
    "Bleaching is triggered mainly by heat.",
    "In 2016, about thirty percent of the shallow-water corals on the reef were killed in a single event.",
    "Corals that survive heat waves are being studied in laboratories to find out why.",
]
GT_HEAD = ["Form", "Example"]
GT_ROWS = [
    ["Present simple: <b>is / are</b> + past participle", "Reefs <b>are found</b> in warm, shallow water."],
    ["Past simple: <b>was / were</b> + past participle", "The reef <b>was damaged</b> in 2016."],
    ["Present perfect: <b>has / have been</b> + past participle", "Bleaching <b>has been recorded</b> worldwide."],
    ["Continuous: <b>is / are being</b> + past participle", "New methods <b>are being tested</b>."],
    ["Impersonal: <b>It is estimated / believed that…</b>", "Add <b>by</b> + agent only if it is new or important."],
]
PARTB_PROMPT = "Rewrite each sentence in the passive. Leave out the agent if it is not important."
PARTB_EX = ("Example: Scientists measure the water temperature every day. → <b>The water temperature is measured "
            "every day.</b>")
PARTB = [
    "Rising ocean temperatures damage many reefs every year.",
    "Divers discovered the bleaching in March.",
    "Volunteers have planted thousands of young corals since 2015.",
    "Scientists are testing new heat-tolerant corals.",
    "People believe that reefs protect coastal towns from storms. <i>(It…)</i>",
    "The government will close the reef to tourists next year.",
]
BUILD_EX = "Example: are / found / reefs / in warm water → <b>Reefs are found in warm water.</b>"
BUILD = [
    "is / bleaching / caused / by heat stress",
    "have / been / new nurseries / built",
    "it / estimated / is / that / reefs protect coasts",
    "are being / by scientists / heat-tolerant corals / studied",
    "as / these algae / zooxanthellae / are known",
]
KEY_5A = [
    "<i>are (often) described as</i> (present simple)",
    "<i>It is estimated that</i> (impersonal)",
    "<i>are known as</i>",
    "<i>is triggered … by</i> (agent with <i>by</i>)",
    "<i>were killed</i> (past simple)",
    "<i>are being studied</i> (present continuous)",
]
KEY_5B = [
    "Many reefs are damaged by rising ocean temperatures every year. (Keep the agent: it is important.)",
    "The bleaching was discovered (by divers) in March.",
    "Thousands of young corals have been planted since 2015.",
    "New heat-tolerant corals are being tested.",
    "It is believed that reefs protect coastal towns from storms.",
    "The reef will be closed to tourists next year.",
]
KEY_5C = [
    "Bleaching is caused by heat stress.",
    "New nurseries have been built.",
    "It is estimated that reefs protect coasts.",
    "Heat-tolerant corals are being studied by scientists.",
    "These algae are known as zooxanthellae.",
]
STAGE5 = [
    "Discovery (5 min): students underline the passive verbs in the six lecture extracts in Part A.",
    "Concept check (3 min): ask why the professor says <i>Bleaching is triggered by heat</i> rather than <i>Heat "
    "triggers bleaching</i> (her topic, bleaching, stays as the subject). Then ask when <i>by</i> + agent is needed: "
    "only when the agent is new or important (<i>by heat</i>), not when it is obvious or unknown (<i>were "
    "killed</i>). Go through the five forms in the table.",
    "Controlled practice (7 min): pairs rewrite the six sentences in Part B in the passive, leaving out the agent "
    "when it isn't important.",
]

PROF = ("Professor Nakamura",
        "Some popular reef destinations now limit the number of visitors each day, charge high entry fees, or close "
        "sites for several months to let reefs recover. Supporters say this is the only way to protect fragile "
        "reefs. Critics say it hurts local people who depend on tourism. Should governments limit tourism to protect "
        "coral reefs? Why or why not?")
POST1 = ("Aisha",
         "Yes. Divers and swimmers break corals, boats drop anchors on them, and some sunscreen chemicals can harm "
         "them. If a reef is destroyed, the tourism disappears anyway, so limits protect local jobs in the long run.")
POST2 = ("Ben",
         "I'm not sure. Tourists are not the main cause of bleaching; warm water is. Closing reefs punishes local "
         "guides and hotel workers for a problem caused mostly by emissions from other countries.")
MODEL_POST = (
    "Aisha and Ben both make valid points, but I think money from tourism should be part of the solution. It is "
    "true that bleaching is caused mainly by warming water, as Ben says. However, a reef that is already stressed by "
    "heat is far less resilient if it is also damaged by anchors and pollution. Instead of banning visitors, "
    "governments could charge a reef fee that is used to fund coral nurseries and to train local guides as "
    "restoration divers. In this way, local jobs would be protected, and tourists would be given a reason to care "
    "about the reef. Admittedly, higher fees might keep some travelers away, but a small fee is better than a reef "
    "that has been destroyed."
)
MODEL_WHY = ("Why it scores well: a new idea (tourist fees that pay for restoration) instead of simply choosing Aisha "
             "or Ben; six passives (<i>is caused, is stressed, is damaged, is used, would be protected, has been "
             "destroyed</i>); a concession (<i>It is true that… However</i>); lesson terms (<i>resilient</i>, and "
             "<i>restoration</i> from <i>restore</i>).")

EMAIL = ("You are planning a diving trip to a coral reef, and you have read that the reef bleached recently. Write "
         "an email to the dive center manager, Ms. Okoro. In your email:",
         ["ask whether the reef is still open to divers",
          "ask what the center does to protect the reef",
          "suggest one way divers could help"],
         "Ms. Okoro, Dive Center Manager")

TOPIC_ROW = "Coral reef bleaching: why are reefs turning white, and can they be saved?"
GRAMMAR_ROW = ("The passive in academic writing: present, past, perfect and continuous passives; <i>by</i> + agent; "
               "<i>It is estimated / believed that…</i>; <i>be known as</i>")
AIMS = ("By the end of the lesson, students can take structured notes on a 4-minute marine biology lecture, summarize "
        "it in 60 seconds, use 10 topic words with correct collocations, describe processes and findings with "
        "passive forms, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the weak forms of <i>was</i> /wəz/ and <i>are</i> /ər/ in passive sentences"
HW_SETUP = ("Elicit polite question forms (<i>Could you tell me whether…?</i>) and one way divers can protect a "
            "reef (no touching, reef-safe sunscreen).")

LECTURE_TITLE = "Why Reefs Turn White"
SPEAKER = "Professor (female), introductory marine biology class."
LECTURE_START = "Okay, everyone, let's get started."
SECOND_HALF = ("the Great Barrier Reef and two solutions", "Let's look at the most famous example")
LECTURE = [
    "Okay, everyone, let's get started. Coral reefs are often described as the rainforests of the sea. And for good "
    "reason: they cover less than one percent of the ocean floor, but they support around a quarter of all marine "
    "species. Hundreds of millions of people depend on them for food and tourism income. It is estimated that "
    "healthy reefs reduce the energy of waves by about ninety-seven percent. So they also protect coastal towns from "
    "storms. Today I want to explain why so many reefs are turning white, and what we can do about it.",
    "First, what is a coral? It looks like a rock or a plant, but it's actually an animal. A coral is a colony of "
    "tiny animals called polyps. And here's the key point: living inside the polyps' tissue are microscopic algae. "
    "These algae are known as zooxanthellae. The relationship is symbiotic. The coral gives the algae shelter, and "
    "the algae use sunlight to make food, supplying up to ninety percent of the coral's energy. The algae also give "
    "corals most of their color.",
    "So what is bleaching? When the water gets too warm, the partnership breaks down. The algae start producing "
    "harmful substances, and the coral expels them. Without its algae, the coral's tissue becomes transparent, and we "
    "see the white skeleton underneath. That's why we call it bleaching. Bleaching is triggered mainly by heat. "
    "Pollution can make things worse, but the key threshold is temperature: water just one degree Celsius above the "
    "normal summer maximum, if it lasts for several weeks, can be enough.",
    "Now, it's important to understand that a bleached coral is not dead. It's starving. If temperatures fall within "
    "a few weeks, the coral can take in new algae and recover. But if the heat lasts too long, the coral dies, and "
    "it's soon covered by seaweed. A reef needs about ten to fifteen years to recover from a severe event. And that's "
    "the problem: heat waves now come much more often than that.",
    "Let's look at the most famous example, Australia's Great Barrier Reef. Mass bleaching was first recorded there "
    "in 1998. Then came 2002, 2016, 2017, 2020, 2022 and 2024. In 2016, about thirty percent of the shallow-water "
    "corals on the reef were killed in a single event. In the northern section, the losses were even higher.",
    "So what can be done? Let me describe two approaches. The first is coral gardening. Small pieces of coral are "
    "grown in underwater nurseries and then attached to damaged reefs. In Florida, for example, restoration groups "
    "have planted hundreds of thousands of corals this way. It works, and it involves local communities. The "
    "downside is scale: a team of divers can restore perhaps a few hectares, while bleaching affects thousands of "
    "square kilometers.",
    "The second approach is more experimental. Some corals survive heat waves that kill their neighbors. Corals that "
    "survive heat waves are being studied in laboratories to find out why. Scientists are breeding these tougher "
    "corals and testing heat-tolerant algae, an approach sometimes called assisted evolution. If it works, restored "
    "reefs could be more resilient than the originals. But it's still early, and some scientists worry about "
    "changing natural ecosystems.",
    "So, what's the takeaway? Restoration can buy time, and it's worth doing. But every expert I know agrees on one "
    "point: no amount of gardening will save reefs if ocean temperatures keep rising. In the long run, the only real "
    "solution is cutting greenhouse gas emissions. Next week, we'll look at another threat to reefs: ocean "
    "acidification.",
]
SUMMARY_MODEL = (
    "The lecture was about coral bleaching. The professor explained that corals are colonies of tiny animals that "
    "live in a symbiotic relationship with algae, which give them most of their energy and color. When the water gets "
    "too warm, the coral expels the algae and turns white. A bleached coral is not dead, but it dies if the heat "
    "lasts too long, and reefs need ten to fifteen years to recover. On the Great Barrier Reef, about thirty percent "
    "of shallow-water corals died in 2016. She described two solutions, coral nurseries and heat-tolerant corals, "
    "but concluded that only cutting emissions can save reefs in the long run."
)
REPEAT = [
    "Coral is an animal, not a plant.",
    "The algae give the coral its color.",
    "Bleaching is triggered mainly by heat.",
    "A bleached coral is not dead, but it's starving.",
    "Small pieces of coral are grown in underwater nurseries.",
    "Corals that survive heat waves are being studied in laboratories.",
    "In the long run, the only real solution is cutting greenhouse gas emissions.",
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
