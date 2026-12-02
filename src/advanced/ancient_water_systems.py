"""Ancient Water Systems — how did qanats and aqueducts move water without engines? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Ancient_Water_Systems_Student_Pack.pdf
  advanced/Ancient_Water_Systems_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/ancient_water_systems.py
"""
import re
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
NOTES_EX = ("Qanat: setting", "Iran is mostly <b>arid</b>, but there is groundwater under the mountains")
NOTES = [
    ("Qanat: how it is built", "a series of vertical @1 dug in a line toward the town<br>"
     "water used for drinking and to @2 fields"),
    ("Qanat: why it is clever", "water flows underground → very little lost through @3<br>"
     "summer heat: over @4 °C"),
    ("Qanat: today", "2016: @5 qanats added to UNESCO's World Heritage List"),
    ("Roman aqueducts", "built over about @6 years<br>slope measured along the whole route by @7"),
    ("Roman aqueducts: in the city", "water first cleaned in settling @8"),
    ("Pont du Gard", "carried water about @9 km to Nîmes"),
    ("Conclusion", "ancient engineers had no @10"),
]
LISTEN_KEY = [
    ("shafts", "a series of vertical shafts is dug in a line toward the town"),
    ("irrigate", "used for drinking and to irrigate fields"),
    ("evaporation", "very little is lost through evaporation"),
    ("40 / forty", "summer heat of over forty degrees"),
    ("11 / eleven", "in 2016, eleven of them were added to UNESCO's World Heritage List"),
    ("500 / five hundred", "over about five hundred years, the Romans built eleven major aqueducts"),
    ("surveyors", "surveyors measured the slope along the entire route"),
    ("tanks", "after being cleaned in settling tanks"),
    ("50 / fifty", "carried water about fifty kilometers to the city of Nîmes"),
    ("engines", "these ancient engineers didn't have engines"),
]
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

SPEAK_TITLE = "Engineers' pitch"
SUMMARY_COVER = ("how a qanat is built, why it is sustainable, how Roman aqueducts worked, the Pont du Gard example, "
                 "and the professor's conclusion.")
HOW_TITLE = "How the pitch works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Engineers:</b> read your card and plan a 1-minute pitch (2 min). <b>Mayor:</b> plan your questions.",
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
    'Pitch set-up (2 min): groups of up to six. Read the five "How the pitch works" steps and the example opening '
    "aloud. Hand out the role cards: five engineers (Qanats, Rain tanks, Covered canals, Stepwells, Gravity pipeline) "
    "and one Mayor. With smaller groups, leave out the Stepwells first, then the Covered canals.",
    "Prep (2 min): engineers read their card and prepare a 1-minute pitch. The Mayor prepares questions.",
    "Pitches (7 min): each engineer pitches (1 min), then open discussion. The Mayor must choose one project and "
    "justify it in 30 seconds.",
    "Feedback (1 min): each Mayor announces the decision and the deciding reason.",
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
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute history of engineering lecture, "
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

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why):
    return {"q": q, "a": a, "p": p, "quote": quote, "why": why}


READ_TITLE = "The Wells with Stairs"
READ_SUB = "India's stepwells and the return of an old idea"
READ = [
    ("A", "In the dry western regions of India, rain falls almost entirely during a few months of the monsoon, and "
          "for the rest of the year water can be very scarce. For more than a thousand years, communities in what "
          "are now the states of Gujarat and Rajasthan responded by building stepwells: deep, stone-lined structures "
          "in which flights of steps lead down to the water. Some were simple and practical; others were decorated "
          "with carved columns and statues. Many served as places of worship and social life as well as water "
          "supply, and travelers stopped at them to rest in the cool air." " Wealthy patrons often paid for their construction as a public service, and the largest took decades "
          "to build."),
    ("B", "The design solved a basic problem. In the region's sandy soil, the level of groundwater rises after the "
          "monsoon and falls steadily during the dry months. An ordinary well works only as long as a rope can reach "
          "the water. In a stepwell, people simply walk further down the steps as the water level drops, so the well "
          "remains usable throughout the year. The deep, shaded structure also keeps the water cool and reduces "
          "evaporation in the intense heat. Some stepwells were more than ten stories deep." " Building them required careful knowledge of the local soil and of how far the water would fall in a "
          "dry year."),
    ("C", "The most famous example is Rani ki Vav, in the town of Patan in Gujarat. Built in the eleventh century, "
          "reportedly by a queen in memory of her husband, the king, it descends seven levels and is decorated with "
          "more than 500 major sculptures. For centuries it was buried by silt after floods from a nearby river, "
          "which protected its carvings from damage. It was excavated in the twentieth century and became a UNESCO "
          "World Heritage Site in 2014. Today it appears on the back of an Indian banknote." " Visitors can still see carvings of gods, dancers and everyday scenes along its walls."),
    ("D", "Under British rule in the nineteenth and twentieth centuries, many stepwells fell out of use. Colonial "
          "officials considered them unhealthy and encouraged piped water and hand pumps instead. As people stopped "
          "using them, stepwells filled with trash and silt, and many were forgotten or built over. At the same time, "
          "the spread of motorized pumps allowed farmers and cities to draw groundwater much faster than rain could "
          "replace it. Water that had once been collected patiently could now be taken in a matter of hours." " Few people at the time understood that the supply underground was limited."),
    ("E", "That second change has become a crisis. In many parts of India, groundwater levels have fallen sharply "
          "over recent decades, and some cities face severe water shortages during dry summers. Engineers and "
          "activists have begun to look again at traditional methods of capturing rainwater. In several cities, "
          "including Jodhpur in Rajasthan, volunteers have cleaned out abandoned stepwells, removing tons of trash so "
          "that the wells can store water again. Some restored stepwells have also become popular with tourists." " Local residents, however, often value them most as places to gather on hot evenings."),
    ("F", "Restored stepwells cannot supply a modern city on their own, and their water is not always safe to drink "
          "without treatment. Their supporters argue, however, that the principle behind them remains valuable: "
          "collect water when it is plentiful, store it underground where it does not evaporate, and use it slowly. "
          "Some new buildings and parks now include modern versions of the stepwell, combining a very old idea with "
          "present-day needs." " In this sense, the stepwell is less a monument to the past than a lesson for the future."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("In western India, most rain falls during the monsoon.", "TRUE"),
     "items": [
         I("All stepwells were decorated with carvings and statues.", "FALSE", "A",
           "Some were simple and practical", "Only some were decorated; others were plain."),
         I("Stepwells were also used for social activities.", "TRUE", "A",
           "served as places of worship and social life", "A direct paraphrase."),
         I("Rani ki Vav was built by a king in memory of his wife.", "FALSE", "C",
           "reportedly by a queen in memory of her husband, the king",
           "The passage says the opposite: a queen built it for her husband."),
         I("Rani ki Vav receives more visitors than any other site in Gujarat.", "NOT GIVEN", "C",
           "became a UNESCO World Heritage Site in 2014", "Fame and status are mentioned, but no visitor numbers."),
         I("Jodhpur was the first Indian city to restore its stepwells.", "NOT GIVEN", "E",
           "In several cities, including Jodhpur in Rajasthan",
           "Jodhpur is one example of several; nothing says it was first."),
     ]},
    {"type": "flow", "title": "How a stepwell works through the year",
     "steps": ["During the {0}, rain raises the level of groundwater.",
               "In the dry months, the water level {1} steadily.",
               "People walk further down the {2} to reach the water.",
               "The well remains {3} throughout the year.",
               "The deep, shaded structure keeps the water cool and reduces {4}."],
     "ex": "monsoon",
     "items": [
         I("", "falls", "B", "falls steadily during the dry months", "<i>Rises</i> describes the monsoon, not the dry months."),
         I("", "steps", "B", "walk further down the steps", "<i>Stairs</i> is in the title but not in this sentence."),
         I("", "usable", "B", "the well remains usable throughout the year",
           "<i>Cool</i> describes the water, which is the next step."),
         I("", "evaporation", "B", "reduces evaporation in the intense heat", "<i>Heat</i> is what causes it."),
     ]},
    {"type": "sentcomp",
     "ex": ("Rani ki Vav is in the town of ___ in Gujarat.", "Patan"),
     "items": [
         I("Rani ki Vav's carvings were protected for centuries because the well was buried by ___.", "silt", "C",
           "buried by silt after floods", "<i>Floods</i> brought the silt; the well was buried by silt."),
         I("Colonial officials encouraged piped water and ___ instead of stepwells.", "hand pumps", "D",
           "encouraged piped water and hand pumps instead",
           "<i>Motorized pumps</i> came later and are a different change."),
         I("Motorized pumps allowed people to draw groundwater faster than ___ could replace it.", "rain", "D",
           "much faster than rain could replace it", "<i>Rivers</i> are not mentioned here."),
         I("In Jodhpur, ___ have cleaned out abandoned stepwells.", "volunteers", "E",
           "volunteers have cleaned out abandoned stepwells", "<i>Engineers and activists</i> study methods; volunteers do the cleaning."),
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
    sec(1, "Interview warm-up", "Speaking · Pairs"),
    "<p>Answer each question for about 45 seconds. No preparation time. After speaking, write a few key "
    "words or a short answer in the space.</p>",
    nlist([q + L(3) for q in INTERVIEW]),
    '<p style="margin-top:8pt"><b>While your partner speaks, write:</b></p>',
    "<p>One strong phrase they used:</p>", L(1),
    "<p>One moment they hesitated or repeated themselves:</p>", L(1),
)

# 2 — Topic vocabulary
ws2 = ws(
    sec(2, "Topic vocabulary", "Vocabulary · Reading"),
    part("A", "Match each word (1–10) to its definition (a–j). Number 0 is an example."),
    ex(f"Example: 0. {EX0[0]} → <b>k</b> ({EX0[1]})"),
    pair(tbl(["#", "Word", "Answer"], [[("0.", "ex"), (EX0[0], "ex"), ("<b>k</b>", "ex")]]
             + [[f"{i}.", w, ""] for i, (w, _) in enumerate(VOCAB, 1)],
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
GN = '<b>{}</b>&nbsp;______________'


def _gn(t):
    return re.sub(r"@(\d+)", lambda m: GN.format(m.group(1)), t)


ws3 = ws(
    sec(4, "Academic lecture", "Listening · Note completion"),
    part("A", PRE_Q),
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
        [[(f"Example:<br>{NOTES_EX[0]}", "ex"), (NOTES_EX[1], "ex")]]
        + [[f'<div style="line-height:2.3">{x}</div>' for x in (a, _gn(b))] for a, b in NOTES],
        cls="tall", widths=["27%", "73%"]),
)
ws3q = ws(
    sec(4, "Academic lecture — questions", "Listening"),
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
    sec(5, SPEAK_TITLE, "Speaking · Groups"),
    part("A", "60-second summary."),
    f"<p>Plan for 1 minute using your notes and your Part D answers, then summarize the lecture to your partner. Cover: {SUMMARY_COVER}</p>",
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
    sec(6, GRAM_TITLE, "Grammar"),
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
    sec(7, "Academic Discussion post", "Writing · 10 min"),
    "<p><b>Time: 10 minutes. Minimum: 100 words.</b> Use at least two structures from Worksheet 6 and two "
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
        "Uses at least two structures from Worksheet 6 (underline them)",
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
    sec(8, "Homework — Write an Email", "About 120 words"),
    f'<div class="bar">{EMAIL[0]}{bullets(EMAIL[1])}</div>',
    "<p>Use a polite, formal register, at least one structure from Worksheet 6 and two words from Worksheet 2.</p>",
    f'<p style="margin-top:6pt"><b>To:</b> <span class="inline-line">{EMAIL[2]}</span>'
    '&nbsp;&nbsp;&nbsp;&nbsp;<b>Subject:</b> <span class="inline-line" style="min-width:170pt">&nbsp;</span></p>',
    L(22),
)

# ── Cover page data ──
COVER = {'about': 'Long before electric pumps and steel pipes, people found clever ways to bring water to dry places. Persians dug underground tunnels for many kilometers, Romans built aqueducts that crossed valleys, and communities in India built deep wells with staircases. Many of these systems used nothing but gravity, and some still work today. As modern cities face water shortages, engineers are taking a fresh look at these old ideas. In this lesson you will explore how ancient water systems worked and what they can teach us.', 'facts': [('Measuring the Nile', "Ancient Egyptians built nilometers, staircases or wells marked with levels, to measure the Nile's yearly flood. The higher the flood, the higher the taxes.", 'British Museum and Egyptology sources on nilometers.'),
    ('Spiral wells of Nazca', 'In southern Peru, spiral-shaped wells called puquios, built by the Nazca people about 1,500 years ago, still bring underground water to fields.', 'Studies of the Nazca puquios; Lasaponara and colleagues, 2016.'),
    ('A giant reservoir', 'The West Baray at Angkor in Cambodia is about 8 km long and 2 km wide, and it was dug around 1,000 years ago.', 'UNESCO World Heritage, Angkor.'),
    ('Digging from both ends', 'Around 700 BCE, workers in Jerusalem dug a water tunnel of about 530 meters from both ends at once, and met in the middle.', "Studies of Hezekiah's Tunnel and the Siloam inscription.")], 'words': [('aqueduct', 'n.', '/ˈæk.wə.dʌkt/', 'a bridge or channel built to carry water', 'The Romans built an aqueduct to bring water to the city.'),
    ('surveyor', 'n.', '/sɚˈveɪ.ɚ/', 'a person who measures land to make maps or plan building', 'The surveyor marked the path for the new road.'),
    ('monsoon', 'n.', '/mɑːnˈsuːn/', 'the season of heavy rain in South Asia', 'The monsoon usually arrives in June.'),
    ('excavate', 'v.', '/ˈek.skə.veɪt/', 'to dig carefully to find buried objects', 'Archaeologists excavated the ancient city.'),
    ('carving', 'n.', '/ˈkɑːr.vɪŋ/', 'an object or pattern cut into wood or stone', 'The temple walls are covered in carvings.'),
    ('shortage', 'n.', '/ˈʃɔːr.t̬ɪdʒ/', 'a situation where there is not enough of something', 'The drought caused a water shortage.'),
    ('descend', 'v.', '/dɪˈsend/', 'to go down', 'We descended the stairs to the basement.'),
    ('plentiful', 'adj.', '/ˈplen.t̬ɪ.fəl/', 'available in large amounts', 'Fresh fruit is plentiful in summer.')], 'think': ['Where does the water in your home come from? Do you know?', 'Can old technologies solve modern problems? Think of an example.']}
COVER_HEADER = header(TOPIC, "Student Pack", PILL, LEDE, fields=True)
COVER_SPEAK = SPEAK_TITLE
COVER_GRAM = GRAM_TITLE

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
    header(TOPIC, GUIDE_KIND, "Teacher",
           "Lesson plan, answer keys and scripts for the Advanced TOEFL lesson pack.", outline=True),
    sec("i", "Lesson overview", "2h15"),
    tbl(["Item", "Detail"], [
        ["Level", "B2+ / C1"],
        ["Total time", "85 min + 15 min break + 50 min"],
        ["Topic", TOPIC_ROW],
        ["Skills", "Speaking, vocabulary, reading, listening, grammar, writing"],
        ["Grammar focus", GRAMMAR_ROW],
        ["TOEFL tasks practiced", "Take an Interview, Complete the Words, academic lecture listening, Build a "
         "Sentence, Academic Discussion, Listen and Repeat, Write an Email (homework)"],
        ["IELTS tasks practiced", f"Academic Reading: {READ_TYPES}. Listening: note completion"],
    ], widths=["24%", "76%"]),
    f"<p><b>Aims.</b> {AIMS}</p>",
    "<p><b>Materials.</b> One student pack per student, Script A to read aloud (or browser text-to-speech, see "
    "Audio), a timer, and phones for optional self-recording.</p>",
    f"<p><b>Prep (10 min).</b> Print one student pack per student, cut up the role cards (Worksheet 5), and "
    f"read Script A aloud once to rehearse the pace. {PREP_EXTRA}</p>",
    sec("ii", "Teacher plan", "8 stages"),
    "<p>Eight stages: five before the break (85 min) and three after (50 min). The reading and the lecture "
    "share the topic, so vocabulary and ideas recycle across all skills.</p>",
    tbl(["#", "Stage", "Time", "Skill", "Interaction", "Material"], [
        ["1", "Interview warm-up", "5 min", "Speaking", "Pairs", "Worksheet 1"],
        ["2", "Topic vocabulary", "15 min", "Vocabulary, reading", "Individual, then pairs", "Worksheet 2"],
        ["3", "Academic reading", "25 min", "Reading (IELTS)", "Individual, then whole class", "Worksheet 3"],
        ["4", "Academic lecture", "25 min", "Listening, note-taking", "Individual, then pairs", "Worksheet 4, Script A"],
        ["5", f"Summary + {SPEAK_TITLE.lower()}", "15 min", "Speaking", "Individual, then groups of 4–6", "Worksheet 5"],
        ["—", "Break", "15 min", "—", "—", "—"],
        ["6", GRAM_TITLE, "20 min", "Grammar", "Pairs", "Worksheet 6"],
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
        f"Students match the 10 words to their definitions alone (5 min). Item 0 (<i>{EX0[0]}</i> — k) is the example.",
        f"Pairs compare. Check answers, drill pronunciation of {PRON} (3 min).",
        f"Students complete the Part B paragraph with the words from Part A, alone (5 min). <i>{STRUCK}</i> is "
        "used in the example and struck out in the box.",
        f"Quick check (2 min). {CLUE}",
    ]),
    stage("Stage 3 — Academic reading (25 min)", READ_STAGE),
    stage("Stage 4 — Academic lecture (25 min)", [
        "Pre-listening (2 min): students write two ideas in Part A. Collect two or three guesses.",
        "First listening, gist (4 min): read Script A aloud once (or play it). Students write the main idea in one "
        "sentence (Part B).",
        'Notes set-up (2 min): read the three "How to complete the notes" steps aloud and go through the '
        "example row. Students read the notes for 1 minute and predict the kind of word for each gap.",
        "Second listening, notes (6 min): read or play it again. Students complete gaps 1–10 (Part C).",
        "Questions (7 min): students answer the 10 questions in Part D from their notes only. No third listening.",
        "Pair check (4 min): partners compare gaps 1–10 and check spelling, then Part D. Go through answers "
        "with the key, focusing on <i>why</i> distractors are wrong.",
    ]),
    stage(f"Stage 5 — Summary + {SPEAK_TITLE.lower()} (15 min)", [
        "60-second summary (3 min): 1 minute to plan from their notes and Part D answers, then students summarize the lecture to a "
        "partner, timed, and swap.",
    ] + STAGE4),
    # keep the Block 2 heading on the same page as Stage 6
    '<div style="page-break-inside:avoid">'
    '<div class="block" style="margin-top:10pt">Break (15 min) · Block 2 (50 min)</div>',
    stage(f"Stage 6 — {GRAM_TITLE} (20 min)", STAGE5 + [
        'Build a Sentence (5 min): go through the three "How to build a sentence" steps and the example, then '
        "students reorder the five scrambled sentences in Part C, a direct copy of the TOEFL task format. "
        "Fastest pair writes answers on the board.",
    ]),
    "</div>",
    stage("Stage 7 — Academic Discussion post (20 min)", [
        "Task intro (2 min): read the prompt aloud. Remind students that the TOEFL rewards a new idea, not a "
        f"repeat of {POST1[0]}'s or {POST2[0]}'s post.",
        "Timed writing (10 min): strict timer. Minimum 100 words, at least two Worksheet 6 structures and two "
        "Worksheet 2 words.",
        "Peer review (4 min): swap papers. Partners use the checklist and underline every Worksheet 6 structure "
        "they find.",
        "Class upgrade (4 min): copy two anonymous sentences onto the board and improve them together. Then show "
        "the model answer from the key.",
    ]),
    stage("Stage 8 — Listen and Repeat + homework set-up (10 min)", [
        "Read the seven sentences in Script C aloud, one at a time. Students repeat exactly, chorally first, then "
        f"two or three individuals per sentence (6 min). Sentences get longer, so watch for dropped words and {REPEAT_WATCH}.",
        f"Homework set-up (4 min): go through the email task on Worksheet 8. {HW_SETUP}",
    ]),
    "<p><b>Homework.</b> Worksheet 8, Write an Email (about 120 words).</p>",
    COVER_KEYCARD,
)

# ── Answer Key ──
key_2a = nlist([f"{w.split(' (')[0]} — {k}" for w, k in VOCAB])
key_2b = nlist(PARA_KEY) + f'<div class="why">{KEY2B_WHY}</div>'
frame_key = tbl(["#", "Answer", "What the professor says"],
                [[str(i), f"<b>{a}</b>", f"<i>…{c}…</i>"] for i, (a, c) in enumerate(LISTEN_KEY, 1)],
                widths=["6%", "22%", "72%"])
key_3d = tbl(["#", "Ans.", "Type", "Why the distractors are wrong"],
             [[str(i), f"<b>{a}</b>", t, w] for i, (a, (t, w)) in enumerate(zip(KEY_3D, WHY_3D), 1)],
             widths=["5%", "7%", "13%", "75%"])
answer_key = ws(
    header(TOPIC, "Answer Key", "Answer Key",
           "Answers for Worksheets 2, 3, 4, 6 and 7. Worksheets 1, 5 and 8 are open tasks with no fixed answers.",
           outline=True),
    kgrid(kcard("2A", "Vocabulary — matching", key_2a), kcard("2B", "Vocabulary — paragraph", key_2b)),
    READ_KEYCARD,
    kcard("4B", "Listening — main idea (sample)", f"<p style='margin:0'>{MAIN_IDEA}</p>"),
    kcard("4C", "Listening — note completion", frame_key),
    kcard("4D", "Listening — questions", key_3d),
    kgrid(kcard("6A", f"{GRAM_SHORT} — discovery", nlist(KEY_5A)), kcard("6C", "Build a Sentence", nlist(KEY_5C))),
    kcard("6B", f"{GRAM_SHORT} — sample answers (accept any accurate structure)", nlist(KEY_5B)),
    kcard("7", f"Model Academic Discussion post (about {len(MODEL_POST.split())} words)",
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
    "<p><b>In class.</b> Do not pause during the first two listenings in Stage 4, to match test conditions.</p>",
)

TEACHER = [overview, steps, answer_key, scripts]

if __name__ == "__main__":
    out = ROOT / "advanced"
    build(STUDENT, out / f"{SLUG}_Student_Pack.pdf", LEVEL, FOOT_TOPIC)
    build(TEACHER, out / f"{SLUG}_Teacher_Guide.pdf", LEVEL, FOOT_TOPIC)
    print("built", out)
