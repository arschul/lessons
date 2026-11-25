"""Ancient Water Systems — how did qanats and aqueducts move water without engines? — Advanced (B2+/C1) TOEFL lesson.

Builds:
  advanced/Ancient_Water_Systems_Student_Pack.pdf
  advanced/Ancient_Water_Systems_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/ancient_water_systems.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lesson_kit import (header, sec, part, L, kcard, nlist, stage, build,
                        ws, ex, wordbox, tbl, note, kgrid, pair)

LEVEL, PILL = "Advanced", "B2+ / C1"

# ═════════════════════════════ LESSON CONTENT ═══════════════════════════════

SLUG = "Ancient_Water_Systems"
TOPIC = FOOT_TOPIC = "Ancient Water Systems"
GUIDE_KIND = "Guide"  # full "Teacher's Guide" is too long for one line with this title
LEDE = "Advanced TOEFL lesson — how did Persian qanats and Roman aqueducts move water without engines?"

INTERVIEW = [
    "Where does the water in your home come from? Do you know?",
    "Has your city ever had a water shortage? What happened?",
    "Should old monuments be protected even if they get in the way of new projects? Why or why not?",
    "Which ancient building or monument would you most like to visit? Why?",
    "Do you think people waste too much water today? Give an example.",
]
SHORT_QS = "1, 2 and 4"

VOCAB = [
    ("gradient", "c"), ("gravity", "h"), ("groundwater", "a"), ("evaporation", "f"), ("shaft", "j"),
    ("maintenance", "e"), ("arid", "b"), ("sustainable", "i"), ("channel", "d"), ("irrigate", "g"),
]
DEFS = {
    "a": "water that is held under the ground in soil and rock",
    "b": "very dry, with little rain",
    "c": "how steep a slope is",
    "d": "a narrow passage along which water flows",
    "e": "the work of keeping something in good condition",
    "f": "the process of a liquid changing into gas, especially because of heat",
    "g": "to supply water to land or crops",
    "h": "the force that pulls things toward the ground",
    "i": "able to continue for a long time without damaging the environment",
    "j": "a long, narrow, vertical passage dug into the ground",
}
EX0 = ("aqueduct", "a structure that carries water over a long distance")
BOX = ["gradient", "gravity", "groundwater", "evaporation", "shaft", "maintenance", "arid", "sustainable",
       "channel", "irrigate"]
STRUCK = "arid"
EX2B = "Example: Much of Iran is <b>arid</b>, with very little rain for most of the year."
PARA = (
    "In dry regions, ancient engineers found clever ways to {1} farmland and supply towns with water. A qanat takes "
    "{2} from deep under a mountain and carries it through an underground {3}. Every few dozen meters, a vertical {4} "
    "connects the tunnel to the surface. Because the water travels underground, very little is lost through {5}, even "
    "in the desert heat. No pumps are needed: the water is moved by {6} alone, so the tunnel must have a very gentle "
    "{7}. The system is also {8}, because it takes only as much water as nature can replace. However, qanats need "
    "regular {9}: workers must climb down to remove mud and repair the walls."
)
PARA_KEY = ["irrigate", "groundwater", "channel", "shaft", "evaporation", "gravity", "gradient", "sustainable",
            "maintenance"]
KEY2B_WHY = ('3 vs 4: a <i>channel</i> carries water along ("through an underground ___"); a <i>shaft</i> is '
             'vertical ("a vertical ___"). 6 vs 7: moved by <i>gravity</i>; a gentle <i>gradient</i>.')
PRON = ("<i>aqueduct</i> /ˈækwəˌdʌkt/, <i>gradient</i> /ˈɡreɪdiənt/, <i>evaporation</i> /ɪˌvæpəˈreɪʃən/, "
        "<i>arid</i> /ˈærɪd/")
CLUE = ("Point out the clues that decide each gap: <i>very little is lost through ___</i> needs a noun for water "
        "turning into gas (evaporation); <i>need regular ___: workers must… repair</i> (maintenance).")

PRE_Q = "Before you listen. How do you think ancient cities got water without pumps or electricity? Write two ideas."
NOTE_ORDER = ("The lecture follows the order of the rows below: first the challenge, then the qanat (origin, how it "
              "is built, advantages), the Roman aqueduct (scale, how it works, an example), lessons and the "
              "conclusion.")
PRONOUN = "he"
EX_ROW = ("Example:<br>The challenge", "move water far with no pumps", "dry regions; gravity only")
FRAME_ROWS = ["Qanat: where and when", "How a qanat is built", "Advantages of qanats", "Roman aqueducts: scale",
              "How an aqueduct works", "Example: Pont du Gard", "Lessons for today", "Professor's conclusion"]
QS = [
    ("What is the lecture mainly about?",
     ["Why Rome eventually collapsed",
      "How modern pumps work",
      "How two ancient water systems moved water using gravity, and what we can learn from them",
      "The history of public baths"]),
    ("Where and when were qanats first developed?",
     ["In Rome, around 300 BCE", "In Persia, about three thousand years ago", "In Spain, in the Middle Ages",
      "In North Africa, about a thousand years ago"]),
    ("What is the first step in building a qanat?",
     ["A well is dug at the foot of a mountain to find water.",
      "A tunnel is dug from the village.",
      "Stone bridges are built over valleys.",
      "Settling tanks are built in the town."]),
    ("Why does the professor mention the vertical shafts?",
     ["To show how water reaches the surface in the village",
      "To explain why qanats are dangerous for children",
      "To explain how workers got air, removed soil and maintained the tunnel",
      "To compare qanats with modern wells"]),
    ("Why does the professor describe qanats as sustainable?",
     ["They are made of recycled stone.",
      "They carry only the water that flows into them naturally, so they don't drain groundwater.",
      "They were built by volunteers.",
      "They are on UNESCO's World Heritage List."]),
    ("What does the professor say about most of the length of Roman aqueducts?",
     ["It ran underground in covered channels.", "It was made of lead pipes.", "It was built as tall bridges.",
      "It crossed the sea."]),
    ("When the water reached Rome, where did it go first?",
     ["To the homes of the wealthy", "To farms outside the city", "To the public baths", "To public fountains"]),
    ("Why does the professor mention that the channel to Nîmes dropped only about 25 centimeters per kilometer?",
     ["To show how precise Roman engineering was",
      "To explain why the water was dirty",
      "To show that the aqueduct was too slow",
      "To compare it with modern pumps"]),
    ("What has happened to many qanats in Iran?",
     ["They have been replaced by Roman aqueducts.",
      "They have been turned into museums.",
      "They have dried up because pumped wells lowered the water table.",
      "They are now used to produce electricity."]),
    ("What is the professor's main point about ancient engineers?",
     ["They were less skilled than modern engineers.",
      "Their methods are too slow for modern cities.",
      "They used forced labor to build everything.",
      "They designed systems that worked with nature and could be maintained for centuries."]),
]
KEY_3D = ["c", "b", "a", "c", "b", "a", "d", "a", "c", "d"]
WHY_3D = [
    ("Main idea", "a, b and d are not discussed; the lecture compares qanats and aqueducts."),
    ("Detail", "They were developed in ancient Persia, today's Iran, about 3,000 years ago."),
    ("Detail", '"First, a well is dug at the foot of a mountain to find the water table."'),
    ("Purpose", "The shafts give air, a way to remove soil and, later, access for maintenance."),
    ("Detail", "A qanat can't take more than flows into it, unlike modern pumps."),
    ("Detail", '"Most of their length ran underground, in covered channels."'),
    ("Detail", "Fountains first, then the baths, and finally the homes of the wealthy."),
    ("Purpose", "Such a tiny, steady drop, achieved with simple instruments, was extraordinary."),
    ("Detail", "Pumped wells lowered the water table, so thousands of qanats dried up."),
    ("Main idea", "They worked with nature and built systems communities could maintain for centuries."),
]
MAIN_IDEA = ("Persian qanats and Roman aqueducts used gravity and careful design to move water over long distances, "
             "and their sustainable principles still offer lessons for dry regions today.")
FRAME_KEY = [
    ["Qanat: where and when", "A Persian invention", "Iran, ~3,000 years ago; arid; groundwater under mountains"],
    ["How a qanat is built", "Well → shafts → tunnel", "Well at foot of mountain; shafts in a line; tunnel joins them; "
     "muqannis"],
    ["Advantages of qanats", "Little evaporation; sustainable", "Underground; can't drain groundwater; 2,000+ years; "
     "UNESCO 2016"],
    ["Roman aqueducts: scale", "A huge system", "11 aqueducts over ~500 years; fountains, baths; Frontinus report, "
     "~97 CE"],
    ["How an aqueduct works", "Gravity + a steady slope", "Mostly underground; route surveyed first; fountains → baths "
     "→ rich homes"],
    ["Example: Pont du Gard", "Extreme precision", "~50 km to Nîmes; bridge ~50 m high; drop ~25 cm per km"],
    ["Lessons for today", "Work with nature", "Over-pumping; Iran's qanats drying up; gravity, low evaporation"],
    ["Conclusion", "Designed to last centuries", "No engines, but worked with nature; communities could maintain them"],
]

SPEAK_TITLE = "Engineers' pitch"
SUMMARY_COVER = ("how a qanat is built, why it is sustainable, how Roman aqueducts worked, the Pont du Gard example, "
                 "and the professor's conclusion.")
HOW_TITLE = "How the pitch works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Engineers:</b> read your card and plan a 1-minute pitch (4 min). <b>Mayor:</b> plan your questions.",
    "Each engineer pitches for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the Mayor asks hard questions and engineers respond to each other.",
    "The Mayor chooses ONE project and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: First, <b>the old tunnels are cleaned</b>. Once <b>the walls have been repaired</b>, "
            "water flows to the city by gravity alone, with no pumps.")
SITUATION = ("Your city, in a dry region, runs short of water every summer. The city council has invited five "
             "engineering teams to pitch ONE project inspired by ancient ideas. The Mayor will choose one.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Engineer", "Restore the old qanats",
     "the city already has three old qanats; repairing them gives free, gravity-fed water with no evaporation.",
     "they produce a limited amount of water, and repair work is slow and dangerous."),
    ("Engineer", "Rooftop rain tanks",
     "like ancient cisterns, every building collects rain in tanks; it's cheap and starts working after one storm.",
     "it hardly rains in summer, exactly when water is needed most."),
    ("Engineer", "Cover the open canals",
     "covering the city's open canals, like Roman channels, would cut evaporation losses dramatically.",
     "it's expensive, and many residents enjoy the open canals as a park."),
    ("Engineer", "Stepwell reservoirs",
     "inspired by India's stepwells, deep public reservoirs store rain from the wet season and keep it cool.",
     "they take years to dig and could be dangerous for children if they aren't managed well."),
    ("Engineer", "Gravity pipeline from the mountains",
     "like an aqueduct, a pipeline from a mountain lake uses no electricity once it is built.",
     "it is the most expensive option, takes five years, and mountain villages may object."),
]
CHAIR = ("Chair", "Mayor",
         "give each team 1 minute, then ask hard questions: How much water will it provide? How soon? Who will "
         "maintain it?",
         "At the end, choose ONE project and explain your decision in 30 seconds.")
USEFUL = "First, … / Once…, … / After that, … / The main advantage is… / I see the problem, but…"
STAGE4 = [
    'Pitch set-up (3 min): groups of up to six. Read the five "How the pitch works" steps and the example opening '
    "aloud. Hand out the role cards: five engineers (Qanats, Rain tanks, Covered canals, Stepwells, Gravity pipeline) "
    "and one Mayor. With smaller groups, leave out the Stepwells first, then the Covered canals.",
    "Prep (4 min): engineers read their card and prepare a 1-minute pitch. The Mayor prepares questions.",
    "Pitches (8 min): each engineer pitches (1 min), then open discussion. The Mayor must choose one project and "
    "justify it in 30 seconds.",
    "Feedback (2 min): each Mayor announces the decision and the deciding reason.",
]

GRAM_TITLE = "Describing a process"
GRAM_SHORT = "Process"
DISC_PROMPT = "Discovery. Underline the words that show the order of steps. Circle the passive verbs."
DISC_EX = "Example: <b>Next,</b> the soil is <b>removed</b> through the shafts."
DISCOVERY = [
    "First, a well is dug at the foot of a mountain to find the water table.",
    "Once water has been found, a series of vertical shafts is dug in a line toward the town.",
    "Next, the workers connect the bottoms of the shafts with a gently sloping tunnel.",
    "Before a single stone was laid, surveyors measured the slope along the entire route.",
    "After being cleaned in settling tanks, the water was sent to public fountains first.",
    "Finally, whatever was left went to the homes of the wealthy, who paid for private pipes.",
]
GT_HEAD = ["Function", "Language"]
GT_ROWS = [
    ["Starting", "<b>First,</b> / <b>To begin with,</b> / <b>The first step is to</b> + verb"],
    ["Continuing", "<b>Then,</b> / <b>Next,</b> / <b>After that,</b> / <b>Once</b> + clause, …"],
    ["Before or after a step", "<b>Before / After</b> + clause or <b>-ing</b>: <i>After being cleaned, …</i>"],
    ["Finishing", "<b>Finally,</b> / <b>The last step is to</b> + verb"],
    ["Passive for processes", "<b>is dug / are connected / was sent</b> (what happens, not who does it)"],
]
PARTB_PROMPT = "Turn the notes into process sentences. Use the words in brackets and a passive verb."
PARTB_EX = "Example: measure the slope <i>(First)</i> → <b>First, the slope is measured.</b>"
PARTB = [
    "dig the trench <i>(Then)</i>",
    "line the channel with waterproof concrete <i>(After that)</i>",
    "cover the channel with stone slabs <i>(Once / the concrete has dried)</i>",
    "clean the water in settling tanks <i>(Before / it reaches the city)</i>",
    "send the water to public fountains <i>(Next)</i>",
    "inspect the channel every year <i>(Finally)</i>",
]
BUILD_EX = ("Example: next, / are connected / the shafts / by a tunnel → <b>Next, the shafts are connected by a "
            "tunnel.</b>")
BUILD = [
    "first, / is dug / a well / near the mountain",
    "once / has been found, / the water / the shafts are dug",
    "after being / the water / cleaned, / flowed to the city",
    "finally, / is covered / the channel / with stone",
    "before / was laid, / a single stone / surveyors measured the slope",
]
KEY_5A = [
    "<i>First</i>; passive: <i>is dug</i>",
    "<i>Once</i>; passives: <i>has been found</i>, <i>is dug</i>",
    "<i>Next</i> (active verb: <i>connect</i>)",
    "<i>Before</i>; passive: <i>was laid</i>",
    "<i>After being cleaned</i>; passive: <i>was sent</i>",
    "<i>Finally</i>; passive: <i>was left</i>",
]
KEY_5B = [
    "Then, the trench is dug.",
    "After that, the channel is lined with waterproof concrete.",
    "Once the concrete has dried, the channel is covered with stone slabs.",
    "Before it reaches the city, the water is cleaned in settling tanks.",
    "Next, the water is sent to public fountains.",
    "Finally, the channel is inspected every year.",
]
KEY_5C = [
    "First, a well is dug near the mountain.",
    "Once the water has been found, the shafts are dug.",
    "After being cleaned, the water flowed to the city.",
    "Finally, the channel is covered with stone.",
    "Before a single stone was laid, surveyors measured the slope.",
]
STAGE5 = [
    "Discovery (5 min): students underline the sequencers and circle the passive verbs in the six lecture extracts in "
    "Part A.",
    'Concept check (3 min): ask "Who digs the well? Does it matter?" (Workers, but the process matters more, so the '
    "passive is natural.) Point out that <i>Once</i> and <i>Before / After</i> join two steps in one sentence, and "
    "that <i>After being cleaned</i> means the water was cleaned first. Note that sentence 3 uses an active verb, "
    "which is also fine when the doer is clear.",
    "Controlled practice (7 min): pairs turn the six notes in Part B into process sentences with the words in "
    "brackets and a passive verb.",
]

PROF = ("Professor Rahimi",
        "In many dry regions, old water systems like qanats are falling apart because modern pumps are cheaper and "
        "easier to use. Some experts say governments should pay to restore these ancient systems, both for their "
        "history and because they use water sustainably. Others prefer modern technology, such as desalination plants. "
        "Should governments invest in restoring ancient water systems? Why or why not?")
POST1 = ("Leila",
         "Yes. Qanats have worked for thousands of years without electricity, and they never use more water than "
         "nature replaces. Restoring them protects both our heritage and our future water supply.")
POST2 = ("Tom",
         "I'm not convinced. A qanat provides very little water compared with what a modern city needs. Desalination "
         "plants can supply millions of people, so that's where the money should go.")
MODEL_POST = (
    "Leila and Tom both make valid points, but I think they are answering different questions. For a large city, Tom "
    "is right: a few qanats could never supply millions of people. For small farming villages, however, the situation "
    "is very different. First, the old tunnels are cleaned and repaired by local workers, which creates jobs. Once the "
    "system is working again, it supplies water by gravity alone, so farmers aren't affected when energy prices rise. "
    "Admittedly, restoration is slow and requires constant maintenance. However, a government could build modern "
    "plants for cities and restore qanats in villages, rather than choosing one solution for every place. "
    "After all, the best water system is the one that a community can actually afford to run."
)
MODEL_WHY = ("Why it scores well: a new idea (different solutions for cities and villages) instead of simply choosing "
             "Leila or Tom; process language (<i>First, … are cleaned and repaired; Once the system is working "
             "again</i>); a concession (<i>Admittedly… However</i>); lesson terms (<i>gravity, maintenance</i>).")

EMAIL = ("Your town's historic fountain, which was once fed by an old water channel, has been dry for two years. "
         "Write an email to the town's heritage officer, Mr. Costa. In your email:",
         ["explain why the fountain matters to local people",
          "ask what is causing the problem",
          "suggest one way to restore it or to raise money for the work"],
         "Mr. Costa, Heritage Officer")

TOPIC_ROW = "Ancient water systems: how did Persian qanats and Roman aqueducts move water without engines?"
GRAMMAR_ROW = ("Describing a process: sequencers (<i>First, Next, Once…, After + -ing, Before…, Finally</i>) with the "
               "passive")
AIMS = ("By the end of the lesson, students can take structured notes on a 4-minute history of engineering lecture, "
        "summarize it in 60 seconds, use 10 topic words with correct collocations, describe a process clearly with "
        "sequencers and passive verbs, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = "Optional: show a photo of the Pont du Gard and a cross-section of a qanat."
REPEAT_WATCH = "the weak forms in passive verbs (<i>is dug</i>, <i>was sent</i>) and the linking in <i>After being</i>"
HW_SETUP = ("Elicit polite request language (<i>I would be grateful if you could…</i>) and one idea for raising money "
            "to restore a monument.")

LECTURE_TITLE = "Engineering Without Engines"
SPEAKER = "Professor (male), introductory history of engineering class."
LECTURE_START = "Good morning."
SECOND_HALF = ("Roman aqueducts and lessons for today", "Now let's move west, to Rome.")
LECTURE = [
    "Good morning. Today I want to talk about engineering without engines. Long before electric pumps or plastic "
    "pipes, people in some of the driest places on Earth built water systems that supplied entire cities, and some "
    "of them still work today. We'll look at two: the Persian qanat and the Roman aqueduct. Both faced the same "
    "challenge: how do you move large amounts of water over long distances using nothing but gravity?",
    "Let's start with the qanat. Qanats were developed in ancient Persia, today's Iran, about three thousand years "
    "ago. Iran is mostly arid, but under the mountains there's groundwater. The problem was getting it to villages "
    "on the plains, sometimes many kilometers away. The solution was a gently sloping tunnel.",
    "Here's how a qanat is built. First, a well is dug at the foot of a mountain to find the water table. Diggers "
    "called muqannis did this dangerous work by hand. Once water has been found, a series of vertical shafts is dug "
    "in a line toward the town. Next, the workers connect the bottoms of the shafts with a gently sloping tunnel. The "
    "shafts provide air for the workers and a way to remove soil, and later they're used for maintenance. Finally, "
    "the water comes to the surface near the village, where it's used for drinking and to irrigate fields.",
    "Why was this so clever? Because the water flows underground, very little is lost through evaporation, even in "
    "summer heat of over forty degrees. And because a qanat can only carry the water that naturally flows into it, "
    "it can't drain the groundwater the way modern pumps can. In other words, it's sustainable. Some qanats in Iran "
    "have been in use for more than two thousand years, and in 2016, eleven of them were added to UNESCO's World "
    "Heritage List.",
    "Now let's move west, to Rome. Over about five hundred years, the Romans built eleven major aqueducts to supply "
    "their capital, and the city had hundreds of public fountains and large public baths. Around the year 97, a "
    "water commissioner named Frontinus wrote a detailed report on the aqueducts, so we know a surprising amount "
    "about how they were managed.",
    "Most people imagine aqueducts as tall stone bridges, but in fact most of their length ran underground, in "
    "covered channels. Before a single stone was laid, surveyors measured the slope along the entire route. The "
    "channel had to descend steadily the whole way, without ever going uphill. When the water reached the city, it "
    "was distributed in a clear order. After being cleaned in settling tanks, the water was sent to public fountains "
    "first. Then it went to the public baths. Finally, whatever was left went to the homes of the wealthy, who paid "
    "for private pipes.",
    "The most famous example is the Pont du Gard in southern France, part of an aqueduct that carried water about "
    "fifty kilometers to the city of Nîmes. The bridge is nearly fifty meters high. But the truly impressive number "
    "is the gradient: on average, the channel drops only about twenty-five centimeters per kilometer. Achieving that "
    "with simple instruments was an extraordinary achievement.",
    "So what can we learn from these systems? Today, many cities pump groundwater faster than nature can replace it. "
    "In parts of Iran itself, pumped wells have lowered the water table so much that thousands of qanats have dried "
    "up. Some engineers now argue that the principles behind qanats should guide water planning in dry regions.",
    "So, my conclusion: these ancient engineers didn't have engines, but they had something we sometimes forget. "
    "They designed systems that worked with nature, not against it, and that communities could maintain for "
    "centuries.",
]
SUMMARY_MODEL = (
    "The lecture compared two ancient water systems that used only gravity. Qanats were developed in Persia about "
    "three thousand years ago. First, a well is dug at the foot of a mountain; then vertical shafts are dug toward "
    "the town and connected by a gently sloping tunnel. Because the water flows underground, little is lost to "
    "evaporation, and qanats are sustainable because they can't drain groundwater. The Romans built eleven aqueducts "
    "for their capital, mostly underground, and the water went first to fountains, then to baths, then to rich homes. "
    "The channel to Nîmes drops only about twenty-five centimeters per kilometer. He concluded that these engineers "
    "worked with nature, not against it."
)
REPEAT = [
    "Water flows downhill.",
    "No pumps were needed.",
    "A well is dug at the foot of a mountain.",
    "Very little water is lost through evaporation.",
    "Most of the aqueduct ran underground, in covered channels.",
    "After being cleaned, the water was sent to public fountains first.",
    "These engineers designed systems that worked with nature, not against it.",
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
