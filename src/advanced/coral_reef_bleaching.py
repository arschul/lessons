"""Coral Reef Bleaching — why are reefs turning white, and can they be saved? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Coral_Reef_Bleaching_Student_Pack.pdf
  advanced/Coral_Reef_Bleaching_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/coral_reef_bleaching.py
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
NOTES_EX = ("Why reefs matter", "cover less than one percent of the ocean <b>floor</b>")
NOTES = [
    ("Why reefs matter", "support around a @1 of all marine species<br>reduce the energy of waves by about @2 %"),
    ("Coral and algae", "the relationship is @3"),
    ("Bleaching: the trigger", "water just @4 °C above the normal summer maximum, for several weeks"),
    ("If the heat lasts", "the dead coral is soon covered by @5"),
    ("Great Barrier Reef", "mass bleaching first recorded in @6"),
    ("Solution 1: coral gardening", "small pieces grown in underwater @7, then attached to reefs<br>"
     "example: @8"),
    ("Solution 2: assisted evolution", "breeding tougher corals; testing heat-tolerant @9"),
    ("Next lecture", "ocean @10"),
]
LISTEN_KEY = [
    ("quarter", "they support around a quarter of all marine species"),
    ("97 / ninety-seven", "reduce the energy of waves by about ninety-seven percent"),
    ("symbiotic", "the relationship is symbiotic"),
    ("1 / one", "water just one degree Celsius above the normal summer maximum"),
    ("seaweed", "the coral dies, and it's soon covered by seaweed"),
    ("1998", "mass bleaching was first recorded there in 1998"),
    ("nurseries", "grown in underwater nurseries and then attached to damaged reefs"),
    ("Florida", "in Florida, for example, restoration groups have planted hundreds of thousands of corals"),
    ("algae", "breeding these tougher corals and testing heat-tolerant algae"),
    ("acidification", "next week, we'll look at another threat to reefs: ocean acidification"),
]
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

SPEAK_TITLE = "Funding panel"
SUMMARY_COVER = ("what coral is, what bleaching is and what causes it, the Great Barrier Reef example, one solution, "
                 "and the professor's conclusion.")
HOW_TITLE = "How the funding panel works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Project leaders:</b> read your card and plan a 1-minute pitch (2 min). <b>Director:</b> plan your questions.",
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
    'Panel set-up (2 min): groups of up to six. Read the five "How the funding panel works" steps and the example '
    "opening aloud. Hand out the role cards: five project leaders (Coral nursery, Heat-tolerant coral lab, Clean "
    "water program, Marine protected area, Climate education campaign) and one Foundation Director. With smaller "
    "groups, leave out the Climate education campaign first, then the Clean water program.",
    "Prep (2 min): leaders read their card and prepare a 1-minute pitch. The Director prepares questions.",
    "Panel (7 min): each leader pitches (1 min), then open discussion. The Director must fund one project and "
    "justify the decision in 30 seconds.",
    "Feedback (1 min): each Director announces the decision and the deciding reason.",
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
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute marine biology lecture, summarize "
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

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why):
    return {"q": q, "a": a, "p": p, "quote": quote, "why": why}


READ_TITLE = "What Reefs Are Worth"
READ_SUB = "Counting the value of coral to the people who live beside it"
READ = [
    ("A", "Coral reefs cover less than one percent of the ocean floor, yet they are home to roughly a quarter of all "
          "known marine species. Biologists have long used such figures to argue for protecting them. In recent "
          "decades, however, a different kind of argument has become common: that reefs are worth protecting not "
          "only for the animals that live on them but for the very practical services they provide to people. "
          "Supporters of this approach believe that governments and businesses are more likely to act when the "
          "value of a reef is expressed in money, because it can then be compared directly with the cost of "
          "saving it." " This shift reflects a wider change in conservation."),
    ("B", "The most obvious service is food. Hundreds of millions of people, many of them in Southeast Asia, the "
          "Pacific and East Africa, eat fish caught on or near reefs, and for coastal communities with few other "
          "sources of protein this can be a matter of survival. Small-scale fishing also provides jobs for those "
          "who catch, clean and sell the fish. When reefs degrade after bleaching, the fish that depend on living "
          "coral for food and shelter decline, and fishers must travel farther or switch to less valuable species. "
          "In some places, families that have fished the same reef for generations have been forced to look for "
          "other work."),
    ("C", "A second service is less visible but potentially more valuable: protection from the sea. A healthy reef "
          "acts like a natural breakwater, absorbing the force of waves before they reach the beach. A widely cited "
          "review published in 2014 found that coral reefs reduce the energy of waves reaching the shore by an "
          "average of 97 percent. Without them, storms would cause far more flooding and erosion along coastlines, "
          "damaging homes, roads and hotels. Building artificial sea walls to provide the same protection would cost "
          "many times more than conserving the reefs that already exist."),
    ("D", "Tourism is the third major benefit. Divers and snorkelers travel long distances to see healthy reefs, and "
          "the money they spend on hotels, boats and restaurants supports entire local economies. In Australia, the "
          "Great Barrier Reef has been estimated to support tens of thousands of jobs, most of them in tourism. Yet "
          "tourism also depends on appearance. A bleached reef that has turned white or become covered in seaweed "
          "attracts far fewer visitors, and operators may lose customers long before scientists declare the reef "
          "dead. Some dive companies now move their trips to healthier sites, which then risk being damaged by "
          "crowds."),
    ("E", "Some reef scientists are uncomfortable with this economic language. They point out that the figures are "
          "often rough estimates, and that putting a price on a reef may suggest it could be replaced if the price "
          "were right. Others worry that reefs far from tourist areas or large cities would be judged less valuable, "
          "even if they are home to rare species found nowhere else. For these critics, the case for protecting "
          "reefs should rest on their natural value as well as their usefulness, and money should be only one part "
          "of the argument." " A reef's worth, they argue, cannot be captured fully by a spreadsheet."),
    ("F", "In practice, the economic argument has already changed some decisions. In 2019, the Mexican state of "
          "Quintana Roo, together with hotel owners and a conservation group, bought an insurance policy for a "
          "stretch of reef along its coast. If a hurricane above a certain strength hits the area, the policy pays "
          "out money that is then used to repair the damaged reef quickly, before broken coral is lost. It was the "
          "first time a reef had been insured in this way, and similar schemes are now being considered in other "
          "countries." " The following year, after Hurricane Delta, the policy paid out for the first time."),
]
RTASKS = [
    {"type": "headings",
     "list": ["Feeding coastal communities", "Insurance turns value into action", "A new way of arguing for reefs",
              "How bleaching kills coral", "A natural defense against storms", "Doubts about putting a price on nature",
              "Why fishers prefer deeper water", "Visitors who come for the view"],
     "ex": ("A", 2),
     "items": [
         I("B", "i", "B", "eat fish caught on or near reefs",
           "Food for coastal people. Not vii: fishers travel <i>farther</i>, but nothing is said about deeper water. "
           "Not iv: bleaching is mentioned only as a cause of fish decline."),
         I("C", "v", "C", "A healthy reef acts like a natural breakwater",
           "Reefs absorb waves and reduce flooding. No other heading mentions protection."),
         I("D", "viii", "D", "Divers and snorkelers travel long distances to see healthy reefs",
           "Tourism depends on how reefs look. Not iv: D shows what bleached reefs look like, not how coral dies."),
         I("E", "vi", "E", "Some reef scientists are uncomfortable with this economic language",
           "Critics doubt money values. Not iii: A introduces the economic argument; E questions it."),
         I("F", "ii", "F", "bought an insurance policy for a stretch of reef",
           "The insurance pays for repairs. Not v: the hurricane is the risk insured, not the reef's defense."),
     ]},
    {"type": "tfng",
     "ex": ("Coral reefs cover less than one percent of the ocean floor.", "TRUE"),
     "items": [
         I("Fishers usually earn more after a reef has been bleached.", "FALSE", "B",
           "fishers must travel farther or switch to less valuable species",
           "Less valuable fish and longer trips mean the opposite of earning more."),
         I("The 2014 review was carried out by Australian scientists.", "NOT GIVEN", "C",
           "A widely cited review published in 2014",
           "The passage gives the year and the finding, not who wrote the review. Australia appears only in D."),
         I("Artificial sea walls are a cheaper option than conserving existing reefs.", "FALSE", "C",
           "would cost many times more than conserving the reefs",
           "Sea walls cost <i>more</i>, not less."),
         I("Tourism operators can lose business before a reef is officially declared dead.", "TRUE", "D",
           "operators may lose customers long before scientists declare the reef dead",
           "<i>Lose customers</i> = lose business; <i>declare</i> = officially say."),
     ]},
    {"type": "table", "title": "Services provided by coral reefs", "limit": "TWO WORDS AND/OR A NUMBER",
     "head": ["Service", "Who benefits", "Key fact"],
     "widths": ["20%", "38%", "42%"],
     "rows": [["Food", "people in Southeast Asia, the Pacific and {0}",
               "Fish provide protein; fishing also creates {1}"],
              ["Coastal protection", "people living along coastlines",
               "Reefs reduce wave energy by an average of {2}"],
              ["Tourism", "hotels, boat operators and {3}", "A bleached reef may be covered in {4}"]],
     "ex": "East Africa",
     "items": [
         I("", "jobs", "B", "Small-scale fishing also provides jobs",
           "<i>Protein</i> is already given in the table; the gap needs what fishing creates."),
         I("", "97 percent", "C", "by an average of 97 percent",
           "<i>97</i> alone is incomplete without <i>percent</i>; <i>2014</i> is the year of the review."),
         I("", "restaurants", "D", "the money they spend on hotels, boats and restaurants",
           "<i>Boats</i> repeats boat operators; restaurants completes the list."),
         I("", "seaweed", "D", "turned white or become covered in seaweed",
           "<i>White</i> describes the color, not what covers the reef."),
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
COVER = {'about': 'Coral reefs look like colorful rocks, but they are built by tiny animals that live in partnership with algae. When the ocean gets too warm, this partnership breaks down, the coral turns white, and it may starve. This is called bleaching, and it has become more frequent as seas warm. Reefs protect coasts, feed millions of people and attract tourists, so their loss affects us all. In this lesson you will learn how bleaching works and what scientists are trying to do about it.', 'facts': [('A giant you can see from orbit', 'The Great Barrier Reef stretches for about 2,300 km and is the largest structure on Earth built by living things.', 'Great Barrier Reef Marine Park Authority.'),
    ('Cousins of jellyfish', 'Corals are animals, not plants or rocks. They belong to the same group as jellyfish and sea anemones.', 'NOAA Ocean Service, coral facts.'),
    ('Older than the pyramids', 'Some deep-sea black corals near Hawaii are more than 4,000 years old.', 'Roark and colleagues, PNAS, 2009; NOAA Ocean Explorer.'),
    ('A night to remember', 'On the Great Barrier Reef, many corals release their eggs at the same time, once a year, a few nights after a full moon.', 'Great Barrier Reef Marine Park Authority, coral spawning.')], 'words': [('polyp', 'n.', '/ˈpɑː.lɪp/', 'a tiny sea animal with a tube-shaped body; corals are made of many polyps', 'Each coral polyp is smaller than a fingernail.'),
    ('algae', 'n. pl.', '/ˈæl.dʒiː/', 'very simple plants that grow in water', 'The pond turned green because of algae.'),
    ('microscopic', 'adj.', '/ˌmaɪ.krəˈskɑː.pɪk/', 'too small to see without a microscope', 'The water was full of microscopic life.'),
    ('acidification', 'n.', '/əˌsɪd.ə.fəˈkeɪ.ʃən/', 'the process of becoming more acidic', 'Ocean acidification makes it harder for shells to grow.'),
    ('snorkeler', 'n.', '/ˈsnɔːr.kəl.ɚ/', 'a person who swims with a breathing tube and mask', 'Snorkelers watched turtles near the beach.'),
    ('breakwater', 'n.', '/ˈbreɪkˌwɑː.t̬ɚ/', 'a wall in the sea that protects a coast from waves', 'The boats were safe behind the breakwater.'),
    ('coastline', 'n.', '/ˈkoʊst.laɪn/', 'the land along the edge of the sea', 'Brazil has a very long coastline.'),
    ('nursery', 'n.', '/ˈnɝː.sɚ.i/', 'a place where young plants or animals are raised', 'Scientists grow baby corals in an underwater nursery.')], 'think': ['Have you ever seen a coral reef, in person or on screen? What do you remember?', 'Who should pay to protect reefs: governments, tourists or businesses?']}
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
