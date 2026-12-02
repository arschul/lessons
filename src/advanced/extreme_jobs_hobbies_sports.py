"""Extreme Jobs, Hobbies and Sports — Advanced (B2+/C1) TOEFL + IELTS reading lesson.
Why do some people crave adventure and risk?

Builds:
  advanced/Extreme_Jobs_Hobbies_Sports_Student_Pack.pdf
  advanced/Extreme_Jobs_Hobbies_Sports_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/extreme_jobs_hobbies_sports.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lesson_kit import (header, sec, part, L, kcard, nlist, stage, build,
                        ws, ex, wordbox, tbl, note, kgrid, pair)

LEVEL, TOPIC, PILL = "Advanced", "Extreme Jobs, Hobbies &amp; Sports", "B2+ / C1"
FOOT_TOPIC = "Extreme Jobs, Hobbies & Sports"
SLUG = "Extreme_Jobs_Hobbies_Sports"

# ═════════════════════════════ STUDENT PACK ═════════════════════════════════

# 1 — Interview warm-up
interview_qs = [
    "What is the most adventurous thing you have ever done? How did you feel before, during and after it?",
    "Would you ever try bungee jumping or skydiving? Why or why not?",
    "Some people say that people in dangerous jobs, like firefighters, should earn much more than other "
    "workers. Do you agree? Why?",
    "Running a marathon is painful and exhausting. Why do you think so many people choose to do it?",
    "Do you think people are born risk-takers, or do they learn to enjoy risk? Give an example.",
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
    ("adrenaline", "e"), ("endurance", "b"), ("daredevil", "d"), ("reckless", "a"),
    ("calculated risk", "f"), ("thrive on (something)", "h"), ("push your limits", "i"),
    ("hazardous", "c"), ("exhilarating", "g"), ("overcome (a fear)", "j"),
]
DEFS = {
    "a": "not thinking about the possible danger of your actions",
    "b": "the ability to keep doing something difficult or tiring for a long time",
    "c": "dangerous, especially to people's health or safety",
    "d": "a person who enjoys doing dangerous things",
    "e": "a hormone your body releases when you are frightened or excited",
    "f": "a danger you accept after thinking carefully about it",
    "g": "very exciting and enjoyable",
    "h": "to enjoy and do well in a situation other people find difficult",
    "i": "to try to do more than you thought you could",
    "j": "to succeed in controlling a feeling or problem",
}
BOX = ["adrenaline", "endurance", "daredevil", "reckless", "calculated risk",
       "thrive on", "push your limits", "hazardous", "exhilarating", "overcome"]
PARA_KEY = ["thrive on", "daredevil", "exhilarating", "endurance", "push your limits",
            "hazardous", "reckless", "calculated risk", "overcome"]
G = '<b>{}.</b> _____________'
para = (
    "Some people seem to {1} danger: the more frightening a situation is, the happier they feel. A typical "
    "{2} will jump off a bridge attached to a rope and describe the experience as {3}. Others prefer tests "
    "of {4}, such as a 100-kilometer race through the mountains, where the goal is to {5} and keep going "
    "long after your body wants to stop. Firefighters, on the other hand, work in {6} conditions because "
    "it is their job, not their hobby. Experts point out that most of these people are not {7}: before every "
    "climb, jump or rescue, they plan carefully and take only a {8}. For many beginners, the hardest part is "
    "simply learning to {9} their fear of heights."
)
for i in range(1, 10):
    para = para.replace("{%d}" % i, G.format(i))

ws2 = ws(
    sec(2, "Topic vocabulary", "Vocabulary · Reading"),
    part("A", "Match each word (1–10) to its definition (a–j). Number 0 is an example."),
    ex("Example: 0. thrill → <b>k</b> (a sudden feeling of excitement and pleasure)"),
    pair(tbl(["#", "Word", "Answer"], [[("0.", "ex"), ("thrill", "ex"), ("<b>k</b>", "ex")]]
             + [[f"{i}.", w, ""] for i, (w, _) in enumerate(VOCAB, 1)],
             cls="tall", widths=["14%", "62%", "24%"], numcol=True),
         tbl(["", "Definition"], [[k, v] for k, v in DEFS.items()]
             + [[("k", "ex"), ("a sudden feeling of excitement and pleasure", "ex")]],
             cls="tall", widths=["12%", "88%"], numcol=True)),
    part("B", "Complete the paragraph with the words from Part A."),
    wordbox(BOX, struck={"adrenaline"}),
    ex("Example: When you jump, your body releases <b>adrenaline</b>, so your heart beats faster."),
    f'<p style="text-align:justify;line-height:2.35">{para}</p>',
)

# 3 — Academic lecture (notes) + questions
NOTES_EX = ("Origin", "trait first studied by Marvin <b>Zuckerman</b> in the 1960s")
NOTES = [
    ("Definition", "high scorers feel restless in @1 situations"),
    ("Reason 1: the brain", "@2 = a chemical linked to reward and motivation"),
    ("Reason 2: risk perception", "high sensation seekers feel less @3 during risky activities"),
    ("Reason 3: flow", "often described by climbers, @4 and long-distance runners"),
    ("Example 1: bungee jumping", "the first jumpers can't have known how the @5 would behave"),
    ("Example 2: marathons", "the challenge is @6<br>runner's high = a feeling of calm and @7"),
    ("Example 3: firefighters", "score slightly above @8 for sensation seeking<br>they train for @9"),
    ("For next class", "think about the @10 thing you've ever done"),
]
LISTEN_KEY = [
    ("predictable", "high scorers… also feel restless in predictable situations"),
    ("dopamine", "dopamine is a chemical linked to reward and motivation"),
    ("anxiety", "they feel less anxiety while doing them"),
    ("surfers", "climbers, surfers and long-distance runners"),
    ("ropes", "they can't have known exactly how the ropes would behave"),
    ("endurance", "the danger is small; the challenge is endurance"),
    ("happiness", "a feeling of calm and happiness during a long run"),
    ("average", "firefighters score slightly above average for sensation seeking"),
    ("years", "they train for years"),
    ("riskiest", "think about the riskiest thing you've ever done"),
]

GN = '<b>{}</b>&nbsp;______________'


def _gn(t):
    return re.sub(r"@(\d+)", lambda m: GN.format(m.group(1)), t)


ws3 = ws(
    sec(4, "Academic lecture", "Listening · Note completion"),
    part("A", "Before you listen. Why do you think some people enjoy danger? Write two ideas."),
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

QS = [
    ("What is the lecture mainly about?",
     ["How to reduce injuries in extreme sports",
      "Why some people are drawn to risk, and how their motives differ",
      "The history of bungee jumping",
      "Why firefighters should earn higher salaries"]),
    ("According to the professor, what is sensation seeking?",
     ["A fear of new or intense experiences",
      "A medical condition that makes people reckless",
      "The need for new, varied and intense experiences",
      "The ability to stay calm in an emergency"]),
    ("When does sensation seeking tend to be highest?",
     ["In early childhood", "In the late teens and early twenties", "In middle age",
      "It stays the same throughout life."]),
    ("What is the professor's view of the research on dopamine?",
     ["It proves that dopamine causes all risk-taking.",
      "It has been rejected by most psychologists.",
      "It applies only to professional athletes.",
      "It is promising, but the evidence is still mixed."]),
    ("Why does the professor mention two friends on a roller coaster?",
     ["To show that the same activity can feel very different to different people",
      "To warn that roller coasters are more dangerous than they look",
      "To compare amusement parks with extreme sports",
      "To explain how the body produces adrenaline"]),
    ("According to the lecture, what is flow?",
     ["A rush of fear just before a dangerous jump",
      "The speed at which a runner finishes a marathon",
      "A state of total concentration when the challenge of a task matches your skill",
      "A training method used by firefighters"]),
    ("What does the professor say about the first modern bungee jumps?",
     ["They took place in New Zealand in the 1990s.",
      "They were part of a scientific experiment.",
      "They were made by professional stunt performers.",
      "They were made in England in 1979 by members of a university club."]),
    ("According to more recent studies, what may play a bigger role in the \"runner's high\"?",
     ["Chemicals called endocannabinoids", "Endorphins", "Dehydration during the race",
      "The cheering of the crowd"]),
    ("What can be inferred about why many firefighters stay in the job for decades?",
     ["Their pay increases every year.",
      "They depend on the adrenaline of emergencies.",
      "Their motivation comes mainly from purpose, not from the thrill.",
      "They have few other career options."]),
    ("What is the professor's main conclusion?",
     ["Extreme sports should be more strictly regulated.",
      "Risk-takers have different motives, and most of them plan carefully.",
      "Sensation seeking is mainly genetic.",
      "Bungee jumpers and firefighters have the same personality."]),
]
KEY_3D = ["b", "c", "b", "d", "a", "c", "d", "a", "c", "b"]


def mc(q, opts):
    o = "<br>".join(f"{l}. {t}" for l, t in zip("abcd", opts))
    return f'{q}<div class="opts">{o}</div>'


ws3q = ws(
    sec(4, "Academic lecture — questions", "Listening"),
    part("D", "Use your notes only. Circle the best answer (a, b, c or d)."),
    nlist([mc(q, o) for q, o in QS], cls="two"),
)

# 4 — Town council debate: who pays for mountain rescues?
CARDS = [
    ("Advocate", "Rescue team chief: keep rescues free",
     "people who are afraid of a bill wait too long to call for help, and late rescues are slower, more "
     "dangerous for the team and more expensive.",
     "local taxpayers keep paying for other people's risky choices, and calls keep rising."),
    ("Advocate", "Tourism board: free rescues + safety campaign",
     "climbers, skiers and hikers bring millions to local hotels and shops; better trail signs and free "
     "safety courses would cut accidents without scaring visitors away.",
     "campaigns are slow, their results are hard to measure, and taxpayers still pay for every rescue."),
    ("Advocate", "Extreme athlete: charge only reckless people",
     "most adventurers plan carefully; only people who ignore closed trails or storm warnings should pay, "
     "which is fair and encourages responsible behavior.",
     "who decides what is reckless? Every bill could become an argument, and people may still delay calling."),
    ("Advocate", "Insurance company: required rescue insurance",
     "a small fee with every climbing, skiing or trail permit covers the full cost of rescues, so nobody gets "
     "a huge bill and taxpayers pay nothing.",
     "it is hard to check every day hiker, it adds paperwork, and local residents may resent paying a fee."),
    ("Advocate", "Local taxpayer: everyone pays their own bill",
     "if you choose a hazardous hobby, you should pay for your own rescue, just as you pay for your own "
     "equipment and lift tickets.",
     "a rescue can cost thousands of dollars; poorer visitors may not call for help, and the town could get "
     "bad publicity."),
]
cards_html = "".join(
    f'<div class="card"><div class="role">{r.upper()}</div><div class="cn">{n}</div>'
    f"<p><b>Your strengths:</b> {s}</p><p><b>Expect criticism:</b> {c}</p></div>"
    for r, n, s, c in CARDS
) + ('<div class="card solid"><div class="role">CHAIR</div><div class="cn">Council Chair</div>'
     "<p><b>Your job:</b> give each advocate 1 minute, then ask hard questions: Will people still call for "
     "help early? Is it fair to local residents? How will we enforce it?</p>"
     "<p>At the end, choose ONE policy and explain your decision in 30 seconds.</p></div>")
ws4 = ws(
    sec(5, "Town council debate", "Speaking · Groups"),
    part("A", "60-second summary."),
    "<p>Plan for 1 minute using your notes and your Part D answers, then summarize the lecture to your partner. Cover: what "
    "sensation seeking is, two reasons some people seek risk, one of the three examples, and the "
    "professor's conclusion.</p>",
    part("B", "Role cards."),
    note("How the debate works", [
        "Read the situation below. Your teacher gives you ONE card.",
        "<b>Advocates:</b> read your card and plan a 1-minute pitch (2 min). <b>Chair:</b> plan your questions.",
        "Each advocate pitches for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
        "Open discussion: the Chair asks hard questions and advocates respond to each other.",
        "The Chair chooses ONE policy and explains the decision in 30 seconds.",
    ]),
    ex("Example pitch opening: The main reason rescues must stay free is that <b>people who fear a bill wait "
       "too long to call</b>. While it's true that <b>taxpayers cover the cost</b>, in the long run late "
       "rescues cost far more."),
    '<div class="bar"><b>The situation.</b> Rescue calls in your mountain town have tripled in ten years, '
    "mostly for climbers, skiers and hikers. Rescues are free and paid for by local taxes. The council must "
    "choose ONE policy today.</div>",
    '<p class="muted small">✂ Cut along the dashed lines. One card per student.</p>',
    f'<div class="cards">{cards_html}</div>',
    '<div class="note" style="margin-top:8pt"><div class="nt small" style="letter-spacing:2pt">USEFUL LANGUAGE</div>'
    '<span class="serif" style="font-style:italic">The main reason is that… / While it\'s true that…, … / '
    "I'd argue that… / That's a fair point, but… / In the long run…</span></div>",
)

# 5 — Speculating about causes and motives
DISCOVERY = [
    "That might explain why some people get bored so easily in a routine job.",
    "Part of the answer may lie in the brain.",
    "Their interest in danger seems to stem from a stronger response to novelty.",
    "The first jumpers must have felt terrified as they stepped off the bridge.",
    "They can't have known exactly how the ropes would behave.",
    "For most firefighters, the job is driven by a desire to help, which explains why many stay in it for decades.",
]
REWRITE = [
    "Leo has run 30 marathons in five years.",
    "Mia screamed all the way down on her first bungee jump.",
    "The climber didn't check the weather forecast before he set off into a storm.",
    "Thousands of people apply to become firefighters every year, even though the job is dangerous.",
    "Sensation seeking is usually highest in people under 25.",
    "My grandfather went skydiving on his 80th birthday.",
]
BUILD = [
    "must / felt / she / have / terrified",
    "their work / driven by / is / a desire to help",
    "can't / known / have / the danger / they",
    "stem from / may / their love of risk / childhood experiences",
    "that's / why / they / under pressure / stay calm",
]
ws5 = ws(
    sec(6, "Speculating about causes and motives", "Grammar"),
    part("A", "Discovery. Underline the words that show how sure the speaker is, or that explain a cause or motive."),
    ex("Example: Boredom <b>could be</b> part of the reason."),
    nlist(DISCOVERY, cls="tight"),
    tbl(["Deduction (how sure?)", "Cause and motive"], [
        ["must / must have + past participle (almost sure: yes)", "stem from / result from + noun"],
        ["might / may / could (have) + past participle (possible)", "be driven by / be motivated by + noun"],
        ["can't / couldn't (have) + past participle (almost sure: no)", "which explains why / that's why + clause"],
        ["seem to / appear to + verb", "the cause lies in + noun"],
        ["probably / is likely to + verb", "due to / because of + noun"],
    ], cls="compact", widths=["52%", "48%"]),
    part("B", "Speculate about each situation in one sentence. Use a different structure from the box each time."),
    ex("Example: Ana quit her bank job to become a mountain guide. → She <b>must have been</b> bored in the office."),
    nlist([c + L(1, short=True) for c in REWRITE]),
    part("C", "Build a Sentence. Put the chunks in the correct order. Add punctuation."),
    note("How to build a sentence", [
        "Use every chunk once. Add no new words.",
        "Find the subject and main verb first, then place the other chunks.",
        "Start with a capital letter and end with a period.",
    ], inline=True),
    ex("Example: have / they / must / trained hard → <b>They must have trained hard.</b>"),
    nlist([b + L(1, short=True) for b in BUILD]),
)

# 6 — Academic Discussion post
CHECKS_L = ["States a clear position early", "Adds a new idea, not a repeat of Sofia or Daniel",
            "Supports it with a reason and a specific example", "Uses at least two structures from Worksheet 6 (underline them)"]
CHECKS_R = ["Uses at least one concession (although / while it's true that…)",
            "Uses at least two words from Worksheet 2", "100 words or more"]
ws6 = ws(
    sec(7, "Academic Discussion post", "Writing · 10 min"),
    "<p><b>Time: 10 minutes. Minimum: 100 words.</b> Use at least two structures from Worksheet 6 and one "
    "concession.</p>",
    '<div class="bar"><b>Professor Okafor:</b> Many schools organize adventure trips, such as rock climbing, '
    "white-water rafting or long mountain hikes, to help teenagers build confidence and resilience. Other "
    "schools have stopped these trips because of the risk of injury and the cost of insurance. Should schools "
    "offer risky activities like these? Why or why not?</div>",
    '<div class="bar soft"><b>Sofia:</b> Yes, they should. On my school climbing trip I was terrified at first, '
    "but with good instructors I reached the top. Facing a real challenge taught me to overcome fear in a way "
    "no classroom could.</div>",
    '<div class="bar soft"><b>Daniel:</b> I disagree. One accident can change a student\'s life forever, and '
    "the school is responsible for every child. Families who want their children to try extreme activities can "
    "do that on weekends, outside school.</div>",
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
    '<div class="bar">You signed up for the City Charity Marathon next month, but you injured your knee '
    "during training. Write an email to the race organizer, Ms. Carter. In your email:"
    '<ul style="margin:2pt 0 0;padding-left:14pt">'
    "<li>explain what happened</li>"
    "<li>ask to switch to the 10K race or move your entry to next year</li>"
    "<li>explain why the charity is important to you</li></ul></div>",
    "<p>Use a polite, formal register, at least one structure from Worksheet 6 and two words from Worksheet 2.</p>",
    '<p style="margin-top:6pt"><b>To:</b> <span class="inline-line">Ms. Carter, Race Organizer</span>'
    '&nbsp;&nbsp;&nbsp;&nbsp;<b>Subject:</b> <span class="inline-line" style="min-width:170pt">&nbsp;</span></p>',
    L(22),
)

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why):
    return {"q": q, "a": a, "p": p, "quote": quote, "why": why}


READ_TITLE = "Danger by Design"
READ_SUB = "How high-risk professions learn to stay alive"
READ = [
    ("A", "Commercial fishing regularly appears near the top of US government lists of the most dangerous jobs, "
          "alongside logging and roofing. Yet the people who do such work rarely describe themselves as "
          "thrill-seekers. For them, danger is not the point of the job but a condition of it, something to be "
          "studied, measured and reduced. Over the past century, several high-risk fields have developed "
          "surprisingly similar tools for doing exactly that, and many of those tools began with a disaster." " The lessons they have learned are now studied by researchers in fields as different as medicine and sport."),
    ("B", "One of the best-known examples comes from aviation. In 1935, a new bomber being tested by Boeing crashed "
          "shortly after takeoff, killing two of the crew." " The pilot was among the most experienced test pilots in the US Army. Investigators found no mechanical fault: the experienced "
          "pilot had simply forgotten to release a locking mechanism on the controls. Newspapers called the aircraft "
          "too complicated for one person to fly. Rather than abandon it, test pilots wrote a short list of steps to "
          "be checked before takeoff, landing and taxiing. With the checklist, the plane flew well over a million "
          "miles without a serious accident, and checklists are now standard in cockpits, operating rooms and on "
          "oil platforms."),
    ("C", "Mountain guides face a different problem: the danger often cannot be seen. In avalanche terrain, the snow "
          "can look stable even when it is about to fail. In 2002, the researcher Ian McCammon studied more than 700 "
          "avalanche accidents in the United States and found that many victims had the training to recognize the "
          "warning signs. What led them astray, he argued, were mental shortcuts, such as following a familiar route "
          "or feeling pressure to keep up with a group. He called these shortcuts heuristic traps, and avalanche "
          "courses now teach people to notice them in themselves." " The traps are dangerous precisely because they feel like good judgment at the time."),
    ("D", "A third tool is the habit of reporting near misses. In many industries, events in which nobody was hurt "
          "used to go unrecorded, yet for every serious accident there are usually dozens of smaller warnings. Since "
          "1976, American pilots have been able to report their own mistakes to a confidential system run by NASA, "
          "and those who report quickly are generally protected from punishment. The idea is simple: an "
          "organization learns more from people who admit errors than from people who hide them. Hospitals and "
          "railways have since copied the approach." " Analysts read thousands of reports each year and publish warnings when they notice a pattern, such as "
          "several crews misreading the same instrument."),
    ("E", "Experts warn, however, that experience can make people careless. The sociologist Diane Vaughan, who "
          "studied the 1986 Challenger space shuttle disaster, described a process she called the normalization of "
          "deviance. Engineers had seen damage to a key seal on earlier flights, but because nothing terrible had "
          "happened, the damage gradually came to seem acceptable. Each success made the next risk look smaller. "
          "The same pattern, safety specialists say, can be seen in climbers who skip checks on easy routes and in "
          "drivers who speed every day without consequences." " Vaughan stressed that the engineers were not breaking rules; the drift happened slowly, through a "
          "series of decisions that each seemed reasonable at the time."),
    ("F", "None of these tools removes danger entirely, and they are not meant to. A firefighter still enters burning "
          "buildings; a fishing crew still sails into storms. What the tools change is the kind of risk people "
          "take. Instead of relying on courage or luck, professionals in these fields rely on routines that make "
          "mistakes visible before they become fatal. The aim, as safety courses often put it, is not to be "
          "fearless but to be predictable." " Many professionals describe this as a relief: once the routine is in place, they can concentrate on "
          "the task itself rather than worrying about what they might have forgotten."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("Commercial fishing is considered one of the most dangerous jobs in the United States.", "TRUE"),
     "items": [
         I("The 1935 bomber crash was caused by a mechanical problem with the aircraft.", "FALSE", "B",
           "Investigators found no mechanical fault",
           "The passage says the opposite: the cause was human error, a locking mechanism left on."),
         I("After the checklist was introduced, the bomber was produced in large numbers for the military.",
           "NOT GIVEN", "B", "With the checklist, the plane flew well over a million miles",
           "We learn the plane flew safely, but nothing about how many were built."),
         I("According to McCammon, many avalanche victims lacked the training to recognize danger.", "FALSE",
           "C", "many victims had the training to recognize the warning signs",
           "The passage says they <i>had</i> the training; shortcuts, not ignorance, misled them."),
         I("Pilots who quickly report their own mistakes to NASA's system are usually protected from punishment.",
           "TRUE", "D", "those who report quickly are generally protected from punishment",
           "A direct paraphrase (<i>generally</i> = <i>usually</i>)."),
         I("The normalization of deviance is now taught in most engineering degree programs.", "NOT GIVEN", "E",
           "described a process she called the normalization of deviance",
           "The idea is explained, but the passage says nothing about university courses. (Avalanche courses in C "
           "teach heuristic traps, a different idea.)"),
     ]},
    {"type": "matchinfo",
     "ex": ("a contrast between dangerous work and thrill-seeking", "A"),
     "items": [
         I("a description of a system that lets people admit errors privately", "D", "D",
           "report their own mistakes to a confidential system",
           "<i>Confidential</i> = privately. B also mentions errors, but no reporting system."),
         I("a claim that repeated success can increase risk", "E", "E", "Each success made the next risk look smaller",
           "F talks about routines, not success making people careless."),
         I("a reference to danger that is hidden from view", "C", "C", "the danger often cannot be seen",
           "A and F mention danger, but never danger that is invisible."),
         I("the reason a new aircraft was not given up", "B", "B",
           "Rather than abandon it, test pilots wrote a short list of steps",
           "Only B discusses the bomber; D is about pilots' reports, not one aircraft."),
     ]},
    {"type": "short",
     "ex": ("In which year did the Boeing test bomber crash?", "1935"),
     "items": [
         I("What had the pilot forgotten to release?", "a locking mechanism", "B",
           "forgotten to release a locking mechanism on the controls",
           "<i>The controls</i> is where it was, not what he forgot. Accept <i>locking mechanism</i>."),
         I("How many avalanche accidents did McCammon study?", "more than 700", "C",
           "studied more than 700 avalanche accidents",
           "<i>700</i> alone is incomplete: the passage says <i>more than</i>."),
         I("What did McCammon call the mental shortcuts that misled people?", "heuristic traps", "C",
           "He called these shortcuts heuristic traps",
           "<i>Mental shortcuts</i> is the description; the question asks for his name for them."),
         I("Which space shuttle disaster did Vaughan study?", "Challenger", "E",
           "studied the 1986 Challenger space shuttle disaster",
           "Accept <i>the Challenger</i> or <i>1986 Challenger</i>; <i>1986</i> alone does not name it."),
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
COVER = {'about': 'Some people earn their living in dangerous places, from fishing boats in winter storms to burning forests. Others choose danger for fun: they jump from cliffs, climb frozen waterfalls or run across deserts. Why do some people seek out risk while others avoid it at all costs? Is it personality, brain chemistry, training, or simply habit? In this lesson you will look at the science of thrill-seeking and at the routines that professionals use to stay alive.', 'facts': [('Faster than sound', 'In 2012, Felix Baumgartner jumped from a balloon about 39 km above New Mexico and became the first skydiver to break the sound barrier without a vehicle.', 'Red Bull Stratos mission, October 2012.'),
    ('Almost half an hour', 'In 2025, Croatian freediver Vitomir Maričić held his breath underwater for 29 minutes and 3 seconds, after breathing from an oxygen tank.', 'Guinness World Records, September 2025.'),
    ('A race through Death Valley', 'The Badwater 135 ultramarathon covers 217 km through Death Valley, California, in July, when temperatures can pass 50 °C.', 'Badwater 135 race information.'),
    ('Firefighters who fly', 'Since 1940, US “smokejumpers” have parachuted into remote forests to fight wildfires before they spread.', 'US Forest Service, history of smokejumping.')], 'words': [('avalanche', 'n.', '/ˈæv.ə.læntʃ/', 'a large mass of snow falling quickly down a mountain', 'The ski area closed because of the avalanche risk.'),
    ('checklist', 'n.', '/ˈtʃek.lɪst/', 'a list of things to check or do, in order', 'The nurse went through the checklist before the operation.'),
    ('near miss', 'n.', '/ˌnɪr ˈmɪs/', 'a situation where an accident almost happens', 'There was a near miss when two cars nearly hit each other.'),
    ('shortcut', 'n.', '/ˈʃɔːrt.kʌt/', 'a quicker way of doing something, or a shorter route', 'We took a shortcut through the park.'),
    ('lead someone astray', 'phr. v.', '/liːd əˈstreɪ/', 'to make someone make a wrong decision', 'Bad advice led him astray.'),
    ('takeoff', 'n.', '/ˈteɪk.ɑːf/', 'the moment when a plane leaves the ground', 'Please switch off your phone before takeoff.'),
    ('dopamine', 'n.', '/ˈdoʊ.pə.miːn/', 'a brain chemical linked to pleasure and reward', 'Winning a game releases dopamine in the brain.'),
    ('thrill-seeker', 'n.', '/ˈθrɪl ˌsiː.kɚ/', 'a person who enjoys exciting, risky activities', 'Thrill-seekers travel the world to try new extreme sports.')], 'think': ['What is the most dangerous thing you have ever done, or would like to try?', 'Should people who do dangerous hobbies pay for their own rescue if something goes wrong? Why or why not?']}
COVER_HEADER = header(TOPIC, "Student Pack", PILL,
           "Advanced TOEFL lesson — why do some people crave adventure and risk?", fields=True)
COVER_SPEAK = "Town council debate"
COVER_GRAM = "Speculating about causes and motives"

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
    header(TOPIC, "Guide", "Teacher",  # full "Teacher's Guide" overflows the line with this title
           "Lesson plan, answer keys and scripts for the Advanced TOEFL lesson pack.", outline=True),
    sec("i", "Lesson overview", "2h15"),
    tbl(["Item", "Detail"], [
        ["Level", "B2+ / C1"],
        ["Total time", "85 min + 15 min break + 50 min"],
        ["Topic", "Extreme jobs, hobbies and sports: why do some people crave adventure and risk?"],
        ["Skills", "Speaking, vocabulary, reading, listening, grammar, writing"],
        ["Grammar focus", "Speculating about causes and motives: modals of deduction (present and past) and "
                          "cause language (<i>stem from, be driven by, which explains why</i>)"],
        ["TOEFL tasks practiced", "Take an Interview, Complete the Words, academic lecture listening, Build a "
         "Sentence, Academic Discussion, Listen and Repeat, Write an Email (homework)"],
        ["IELTS tasks practiced", f"Academic Reading: {READ_TYPES}. Listening: note completion"],
    ], widths=["24%", "76%"]),
    "<p><b>Aims.</b> By the end of the lesson, students can complete notes on a 4-minute psychology "
    "lecture, summarize it in 60 seconds, use 10 topic words with correct collocations, speculate about "
    "people's feelings and motives with present and past modals, and write a 100+ word academic discussion "
    "post in 10 minutes.</p>",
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
        ["5", "Summary + town council debate", "15 min", "Speaking", "Individual, then groups of 4–6", "Worksheet 5"],
        ["—", "Break", "15 min", "—", "—", "—"],
        ["6", "Speculating about causes and motives", "20 min", "Grammar", "Pairs", "Worksheet 6"],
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
        "Students match the 10 words to their definitions alone (5 min). Item 0 (<i>thrill</i> — k) is the example.",
        "Pairs compare. Check answers, drill pronunciation of <i>adrenaline</i> /əˈdrɛnəlɪn/, <i>exhilarating</i> "
        "/ɪɡˈzɪləreɪtɪŋ/, <i>hazardous</i> /ˈhæzərdəs/, <i>endurance</i> /ɪnˈdʊrəns/ (3 min).",
        "Students complete the Part B paragraph with the words from Part A, alone (5 min). <i>Adrenaline</i> is "
        "used in the example.",
        "Quick check (2 min). Point out the clues that decide each gap: <i>A typical ___ will jump</i> needs a "
        "noun (daredevil); <i>most of these people are not ___</i> needs an adjective (reckless).",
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
    stage("Stage 5 — Summary + town council debate (15 min)", [
        "60-second summary (3 min): 1 minute to plan from their notes and Part D answers, then students summarize the lecture to a "
        "partner, timed, and swap.",
        'Debate set-up (2 min): groups of up to six. Read the five "How the debate works" steps and the example '
        "pitch opening aloud. Hand out the role cards: five advocates (Rescue team chief, Tourism board, Extreme "
        "athlete, Insurance company, Local taxpayer) and one Council Chair. With smaller groups, leave out the "
        "Insurance company first, then the Tourism board.",
        "Prep (2 min): advocates read their card and prepare a 1-minute pitch. The Chair prepares questions.",
        "Debate (7 min): each advocate pitches (1 min), then open discussion. The Chair must pick one policy and "
        "justify the decision in 30 seconds.",
        "Feedback (1 min): each Chair announces the decision and the deciding reason.",
    ]),
    '<div class="block" style="margin-top:10pt;page-break-after:avoid">Break (15 min) · Block 2 (50 min)</div>',
    stage("Stage 6 — Speculating about causes and motives (20 min)", [
        "Discovery (5 min): students underline the deduction and cause language in the six lecture extracts "
        "in Part A.",
        "Concept check (3 min): draw a line from 0% to 100% on the board and place <i>can't have known</i>, "
        "<i>might have felt</i> and <i>must have felt</i> on it. Ask \"Was the professor there in 1979? So how "
        "can he say <i>must</i>?\" (He is deducing from evidence.) Then board the cause phrases and their "
        "patterns: <i>stem from + noun</i>, <i>be driven by + noun</i>, <i>which explains why + clause</i>.",
        "Controlled practice (7 min): pairs write one speculative sentence for each of the six situations in "
        "Part B, using a different structure each time.",
        'Build a Sentence (5 min): go through the three "How to build a sentence" steps and the example, then '
        "students reorder the five scrambled sentences in Part C, a direct copy of the TOEFL task format. "
        "Fastest pair writes answers on the board.",
    ]),
    stage("Stage 7 — Academic Discussion post (20 min)", [
        "Task intro (2 min): read the prompt aloud. Remind students that the TOEFL rewards a new idea, not a "
        "repeat of Sofia's or Daniel's post.",
        "Timed writing (10 min): strict timer. Minimum 100 words, at least two Worksheet 6 structures and one "
        "concession.",
        "Peer review (4 min): swap papers. Partners use the checklist and underline every Worksheet 6 structure "
        "they find.",
        "Class upgrade (4 min): copy two anonymous sentences onto the board and improve them together. Then show "
        "the model answer from the key.",
    ]),
    stage("Stage 8 — Listen and Repeat + homework set-up (10 min)", [
        "Read the seven sentences in Script C aloud, one at a time (or play them). Students repeat exactly, "
        "chorally first, then two or three individuals per sentence (6 min). Sentences get longer, so watch for "
        "dropped words and the weak form of <i>have</i> in <i>must have</i> /ˈmʌstəv/.",
        "Homework set-up (4 min): go through the email task on Worksheet 8. Elicit polite request language "
        "(<i>I was wondering if it would be possible to…</i>) and one reason a charity might matter to someone.",
    ]),
    "<p><b>Homework.</b> Worksheet 8, Write an Email (about 120 words).</p>",
    COVER_KEYCARD,
)

# ── Answer Key ──
key_2a = nlist([f"{w.split(' (')[0]} — {k}" for w, k in VOCAB])
key_2b = nlist(PARA_KEY) + ('<div class="why">2 vs 7: "A typical ___ will jump" needs a noun (<i>daredevil</i>); '
                            '"are not ___" needs an adjective (<i>reckless</i>). 1 vs 5: "seem to ___ danger" '
                            'takes an object (<i>thrive on</i>).</div>')
frame_key = tbl(["#", "Answer", "What the professor says"],
                [[str(i), f"<b>{a}</b>", f"<i>…{c}…</i>"] for i, (a, c) in enumerate(LISTEN_KEY, 1)],
                widths=["6%", "22%", "72%"])
WHY_3D = [
    ("Main idea", "a and d are never discussed; c is only one small part of the lecture."),
    ("Detail", "He defines it as the need for new, varied and intense experiences; a is the opposite; b and d are "
               "not mentioned."),
    ("Detail", "It tends to peak in the late teens and early twenties, then declines slowly, so c and d are wrong."),
    ("Attitude", 'He says "the evidence here is still mixed, but it\'s a promising line of research", so a is too '
                 "strong; b and c are not stated."),
    ("Purpose", "The ride is identical but the experience is not; he is not warning about danger (b) or explaining "
                "adrenaline (d)."),
    ("Detail", "Csikszentmihalyi's flow is total concentration when challenge matches skill; a describes fear, "
               "not flow."),
    ("Detail", "Members of an Oxford University club jumped from the Clifton Suspension Bridge in 1979; New Zealand (a) "
               "is not mentioned."),
    ("Detail", "Researchers used to credit endorphins (b), but recent studies suggest endocannabinoids may play a "
               "bigger role."),
    ("Inference", "The job is driven by a desire to help, which explains why many stay for decades; pay (a) and "
                  "options (d) are not mentioned, and b contradicts the lecture."),
    ("Main idea", "Motives differ, and most people who do extreme activities are careful planners, not reckless "
                  "thrill-seekers. c and d contradict the lecture; a is not discussed."),
]
key_3d = tbl(["#", "Ans.", "Type", "Why the distractors are wrong"],
             [[str(i), f"<b>{a}</b>", t, w] for i, (a, (t, w)) in enumerate(zip(KEY_3D, WHY_3D), 1)],
             widths=["5%", "7%", "13%", "75%"])
key_5a = nlist(["<i>might</i>; <i>explain why</i> (cause)", "<i>may</i>; <i>lie in</i> (cause)",
                "<i>seems to</i>; <i>stem from</i> (cause)", "<i>must have felt</i> (almost sure: yes)",
                "<i>can't have known</i> (almost sure: no)",
                "<i>is driven by</i>; <i>which explains why</i> (cause)"])
key_5c = nlist([
    "She must have felt terrified.",
    "Their work is driven by a desire to help.",
    "They can't have known the danger.",
    "Their love of risk may stem from childhood experiences.",
    "That's why they stay calm under pressure.",
])
key_5b = nlist([
    "Leo must love pushing his limits. / His hobby is probably driven by a need for challenge.",
    "Mia must have been terrified. / She can't have enjoyed the first jump very much.",
    "He can't have known that a storm was coming. / He might have underestimated the danger.",
    "Their choice is often driven by a desire to help others, which explains why so many apply.",
    "This may stem from the way the brain responds to novelty at that age.",
    "He might have wanted to prove that age is just a number.",
])
model_post = (
    '<p class="serif">Both Sofia and Daniel make reasonable points, but I think they are missing one group of '
    "students: those whose families could never pay for climbing or rafting. For these teenagers, a school trip "
    "may be their only chance to push their limits in a safe, supervised setting. Daniel's concern probably "
    "comes from cases where trips were badly organized, and that risk is real. However, accidents usually stem "
    "from poor planning rather than from the activity itself. If schools hire certified instructors and teach "
    "students how to judge a calculated risk, the danger becomes much smaller. In my view, cancelling these trips "
    "would not make students safer; it would simply mean that only wealthier teenagers get the chance to "
    "overcome their fears and discover what they are capable of.</p>"
    '<div class="why">Why it scores well: a new idea (fair access) instead of simply choosing Sofia or Daniel; '
    "four Worksheet 6 structures (<i>may be, probably comes from, stem from, would</i>); one concession "
    "(<i>…and that risk is real. However,</i>); three lesson terms (<i>push their limits, calculated risk, "
    "overcome</i>).</div>"
)
answer_key = ws(
    header(TOPIC, "Answer Key", "Answer Key",
           "Answers for Worksheets 2, 3, 4, 6 and 7. Worksheets 1, 5 and 8 are open tasks with no fixed answers.",
           outline=True),
    kgrid(kcard("2A", "Vocabulary — matching", key_2a), kcard("2B", "Vocabulary — paragraph", key_2b)),
    READ_KEYCARD,
    kcard("4B", "Listening — main idea (sample)",
          "<p style='margin:0'>Some people crave risk because of sensation seeking, which may be linked to the "
          "brain, to how they perceive danger and to the experience of flow; but motives differ, and most "
          "risk-takers plan carefully.</p>"),
    kcard("4C", "Listening — note completion", frame_key),
    kcard("4D", "Listening — questions", key_3d),
    kgrid(kcard("6A", "Speculating — discovery", key_5a), kcard("6C", "Build a Sentence", key_5c)),
    kcard("6B", "Speculating — sample answers (accept any accurate structure)", key_5b),
    kcard("7", "Model Academic Discussion post (about 135 words)", model_post),
)

# ── Scripts ──
LECTURE = [
    "Okay, let's begin. Picture this: you're standing on a bridge, there's a rope tied around your ankles, and "
    "you're about to jump. Some of you are probably thinking, \"Never.\" Others are thinking, \"When can I go?\" "
    "So today's question is: why are some people drawn to danger while others avoid it?",
    "Psychologists call this trait sensation seeking. The idea comes from Marvin Zuckerman, an American "
    "psychologist who began studying it in the 1960s. Simply put, sensation seeking is the need for experiences "
    "that are new, varied and intense, and the willingness to take risks to get them. Zuckerman found that high "
    "scorers on his scale also feel restless in predictable situations. That might explain why some people get "
    "bored so easily in a routine job.",
    "Sensation seeking isn't spread evenly across the population. On average, it tends to peak in the late "
    "teens and early twenties, and then it declines slowly with age. That may be one reason car insurance costs "
    "more for young drivers.",
    "So where does it come from? Part of the answer may lie in the brain. Dopamine is a chemical linked to "
    "reward and motivation. Some studies suggest that in high sensation seekers, the brain releases more dopamine "
    "in response to something new or exciting. In other words, their interest in danger seems to stem from a "
    "stronger response to novelty. I should say the evidence here is still mixed, but it's a promising line of "
    "research.",
    "The second piece is how people perceive risk. Imagine two friends on the same roller coaster. One is "
    "screaming in terror; the other is almost bored. The ride is identical, but their experience is not. Research "
    "shows that high sensation seekers tend to judge risky activities as less dangerous, and they feel less "
    "anxiety while doing them.",
    "The third piece is something called flow. The psychologist Mihaly Csikszentmihalyi used this word for a "
    "state of total concentration, when the challenge of a task matches your skill. Time seems to disappear. "
    "Climbers, surfers and long-distance runners often describe exactly this feeling, and for many of them it's "
    "the real reward, not the danger itself.",
    "Let's apply this to three examples. Bungee jumping is close to a pure thrill. The first modern jumps were "
    "made in 1979, when members of an Oxford University club leapt from the Clifton Suspension Bridge in England. "
    "The first jumpers must have felt terrified as they stepped off the bridge. They can't have known exactly how "
    "the ropes would behave.",
    "Marathons are different. The danger is small; the challenge is endurance. Runners often talk about a "
    "\"runner's high,\" a feeling of calm and happiness during a long run. Researchers used to credit endorphins, "
    "but more recent studies suggest that other chemicals, called endocannabinoids, may play a bigger role.",
    "And firefighters? Here the risk is real, but it's part of a job. Some studies have found that firefighters "
    "score slightly above average for sensation seeking. Yet when you ask them, most talk about helping people "
    "and about the team. For most firefighters, the job is driven by a desire to help, which explains why many "
    "stay in it for decades. And they don't ignore danger: they train for years so that every risk they take is "
    "a calculated one.",
    "So, what's the takeaway? Risk-taking is not one single trait. A bungee jumper, a marathon runner and a "
    "firefighter may look similar from the outside, but their motives are very different. And, perhaps "
    "surprisingly, most people who do extreme activities are careful planners, not reckless thrill-seekers.",
    "For next class, think about the riskiest thing you've ever done. What was really driving you? We'll start "
    "there next time.",
]
REPEAT = [
    "Some people love danger.",
    "Her heart was racing at the top.",
    "Firefighters take calculated risks every day.",
    "Sensation seeking tends to peak in our early twenties.",
    "The first jumpers must have felt terrified on the bridge.",
    "For most firefighters, the job is driven by a desire to help others.",
    "Most people who do extreme sports are careful planners, not reckless thrill-seekers.",
]
scripts = ws(
    header(TOPIC, "Scripts", "Teacher",
           "Teacher-read scripts. If the audio fails, read Script A aloud at a natural pace; it runs about 4 minutes.",
           outline=True),
    sec("A", 'Lecture: "Why We Crave Risk"', "About 620 words"),
    '<p class="serif muted" style="font-style:italic">Professor (male), introductory psychology class.</p>',
    "".join(f'<p class="serif">{p}</p>' for p in LECTURE),
    '<div style="page-break-inside:avoid">',
    sec("B", "Model 60-second summary", "About 120 words"),
    '<p class="serif">The lecture was about why some people are drawn to risk. The professor explained '
    "sensation seeking, Marvin Zuckerman's term for the need for new, varied and intense experiences. It tends to "
    "peak in the late teens and early twenties. He gave three possible reasons for it: the brain may release more "
    "dopamine in response to novelty, high sensation seekers perceive less risk, and many people enjoy the "
    "feeling of flow, when the challenge matches their skill. He then compared bungee jumping, which is close to "
    "a pure thrill, marathons, which test endurance, and firefighting, which is driven by a desire to help. He "
    "concluded that motives differ, and that most risk-takers plan carefully.</p></div>",
    sec("C", "Listen and Repeat", "7 sentences"),
    "<p>Read each sentence once at natural speed. Students repeat it exactly.</p>",
    nlist(REPEAT, cls="tight"),
    sec("♪", "Audio", "Browser text-to-speech"),
    "<p>Play Script A and Script C through the browser's built-in text-to-speech, or read them live.</p>",
    tbl(["Track", "Where it starts", "Length"], [
        ["Script A, full lecture", '"Okay, let\'s begin."', "About 4 min"],
        ['Script A, second half (the three examples)', '"Let\'s apply this to three examples."', "About 1.5 min"],
        ["Script C, Listen and Repeat", "Sentence 1", "About 1.5 min with gaps"],
    ], widths=["46%", "34%", "20%"]),
    "<p><b>Settings.</b> Speed 0.95× suits advanced learners and is close to TOEFL lecture pace; raise it to "
    "1.05× for a challenge. Repeat gap 5 seconds; use 7–8 seconds for sentences 6 and 7.</p>",
    '<p><b>Best voices.</b> In Edge, pick a "Microsoft … Online (Natural)" US English voice. In Chrome, pick '
    '"Google US English". Test the voice on the classroom speakers before the lesson.</p>',
    "<p><b>In class.</b> Do not pause during the first two listenings in Stage 4, to match test conditions. "
    "Backup: in Edge, select Script A and right-click → Read aloud selection, or read it live.</p>",
)

TEACHER = [overview, steps, answer_key, scripts]

if __name__ == "__main__":
    out = ROOT / "advanced"
    build(STUDENT, out / f"{SLUG}_Student_Pack.pdf", LEVEL, FOOT_TOPIC)
    build(TEACHER, out / f"{SLUG}_Teacher_Guide.pdf", LEVEL, FOOT_TOPIC)
    print("built", out)
