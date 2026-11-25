"""The Gig Economy — is working for an app a new kind of freedom or a new kind of insecurity? — Advanced (B2+/C1) TOEFL lesson.

Builds:
  advanced/Gig_Economy_Student_Pack.pdf
  advanced/Gig_Economy_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/gig_economy.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lesson_kit import (header, sec, part, L, kcard, nlist, stage, build,
                        ws, ex, wordbox, tbl, note, kgrid, pair)

LEVEL, PILL = "Advanced", "B2+ / C1"

# ═════════════════════════════ LESSON CONTENT ═══════════════════════════════

SLUG = "Gig_Economy"
TOPIC = FOOT_TOPIC = "The Gig Economy"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — is working for an app a new kind of freedom or a new kind of insecurity?"

INTERVIEW = [
    "Have you ever used an app to order food, a ride or a service? What was the experience like?",
    "Would you prefer a job with flexible hours or a job with a fixed schedule? Why?",
    "Some people say gig work is fine for students, but not for adults with families. Do you agree? Why?",
    'What makes a job a "good job," in your opinion? Give two reasons.',
    "Do you think robots and apps will replace many jobs in the next twenty years? Explain.",
]
SHORT_QS = "1, 2 and 4"

VOCAB = [
    ("freelance", "d"), ("flexible", "a"), ("precarious", "h"), ("algorithm", "f"), ("benefits", "j"),
    ("exploit", "c"), ("autonomy", "i"), ("commission", "b"), ("contractor", "e"), ("entitled to", "g"),
]
DEFS = {
    "a": "able to change easily to suit new conditions",
    "b": "a share of the money from each sale or job, paid to a company",
    "c": "to treat someone unfairly in order to profit from their work",
    "d": "working for several clients instead of one employer",
    "e": "a person who is paid to do work but is not an employee",
    "f": "a set of computer rules used to make decisions",
    "g": "having a legal right to something",
    "h": "not safe or certain; likely to get worse",
    "i": "the freedom to make your own decisions",
    "j": "extras that employers provide, such as health insurance or paid vacation",
}
EX0 = ("gig", "a single job or task that is paid separately")
BOX = ["freelance", "flexible", "precarious", "algorithm", "benefits", "exploit", "autonomy", "commission",
       "contractor", "entitled to"]
STRUCK = "freelance"
EX2B = "Example: She works as a <b>freelance</b> designer for clients in three countries."
PARA = (
    "Many people like gig work because the hours are {1}: they can work in the morning, at night or not at all. They "
    "also enjoy the {2} of choosing which jobs to accept. However, the platform usually takes a {3} of twenty to "
    "thirty percent from every job. Because most drivers are classified as an independent {4}, they don't receive "
    "{5} such as health insurance or paid vacation, and their income can be {6}: a quiet week means less money for "
    "rent. Jobs are given out by an {7}, not by a human manager. Critics say some platforms {8} their workers, and "
    "they argue that drivers should be {9} the minimum wage."
)
PARA_KEY = ["flexible", "autonomy", "commission", "contractor", "benefits", "precarious", "algorithm", "exploit",
            "entitled to"]
KEY2B_WHY = ("1 vs 2: <i>the hours are ___</i> needs an adjective (flexible); <i>enjoy the ___ of choosing</i> needs "
             "a noun (autonomy). 9: <i>be entitled to</i> + noun.")
PRON = ("<i>precarious</i> /prɪˈkɛriəs/, <i>algorithm</i> /ˈælɡəˌrɪðəm/, <i>autonomy</i> /ɔˈtɑnəmi/, "
        "<i>entitled</i> /ɪnˈtaɪtəld/")
CLUE = ("Point out the clues that decide each gap: <i>takes a ___ of twenty to thirty percent</i> needs a noun for a "
        "share of money (commission); <i>an independent ___</i> needs a noun for a person (contractor).")

PRE_Q = "Before you listen. What is good and bad about working for an app, like a delivery app? Write two ideas."
NOTE_ORDER = ("The lecture follows the order of the rows below: first a definition, then the size of the gig economy, "
              "two advantages, two disadvantages, the legal debate and the conclusion.")
PRONOUN = "he"
EX_ROW = ("Example:<br>Definition", "short tasks, paid per task via an app", '"gig" comes from music; Uber '
          "launched in 2010")
FRAME_ROWS = ["How big is it?", "Advantage 1: flexibility", "Advantage 2: easy entry", "Disadvantage 1: insecurity",
              "Disadvantage 2: algorithms", "Legal debate: UK, 2021", "Other approaches", "Professor's conclusion"]
QS = [
    ("What is the lecture mainly about?",
     ["How Uber became a global company",
      "The benefits and problems of gig work and the debate about regulating it",
      "Why musicians are paid per performance",
      "How to become a successful freelance designer"]),
    ("According to the professor, where does the word gig come from?",
     ["From computer programming", "From the name of an early app",
      "From music, where a musician plays a gig and moves on", "From a type of taxi"]),
    ("What did the 2021 Pew survey find?",
     ["About sixteen percent of American adults had earned money through a gig platform.",
      "Most gig workers work full time.",
      "Gig work had replaced most office jobs.",
      "Gig workers earn more than employees."]),
    ("According to the professor, what do many gig workers value most?",
     ["High pay", "Company benefits", "Working with a team", "The freedom to decide when to work"]),
    ("What can be inferred about gig work for students?",
     ["It is less risky because they usually don't depend on it to support a family.",
      "It is illegal in most countries.",
      "It pays students more than adults.",
      "It prevents them from studying."]),
    ("Why does the professor mention fuel, insurance and repairs?",
     ["To explain how cars are maintained",
      "To show that drivers' real earnings are lower than they appear",
      "To compare taxis with buses",
      "To argue that platforms pay for these costs"]),
    ("What does the professor say about algorithms?",
     ["They make the work safer.",
      "They are controlled by the drivers.",
      "They can remove workers with low ratings, sometimes without human contact.",
      "They are banned in Europe."]),
    ("What did the UK Supreme Court decide in 2021?",
     ["Uber drivers are workers, entitled to the minimum wage and paid vacation.",
      "Uber must leave the UK.",
      "Drivers are independent contractors.",
      "Customers must pay higher prices."]),
    ("How is Spain's approach different from California's?",
     ["Spain banned gig apps completely.",
      "California gave drivers more benefits than Spain did.",
      "Spain treats delivery riders as employees, whereas California kept drivers as contractors.",
      "There is no real difference."]),
    ("What is the professor's overall view of the gig economy?",
     ["It should be banned.",
      "It is good for everyone.",
      "It mainly benefits customers.",
      "Whether it is good depends on who is doing the work."]),
]
KEY_3D = ["b", "c", "a", "d", "a", "b", "c", "a", "c", "d"]
WHY_3D = [
    ("Main idea", "a, c and d are minor details or not discussed."),
    ("Detail", '"A musician plays a gig, gets paid, and moves on."'),
    ("Detail", "About 16% had ever earned money this way; for most, it is extra income (b)."),
    ("Detail", "Many say autonomy, deciding when to log on, is what they value most."),
    ("Inference", 'Gig work is "not nearly as risky" for a student as for someone supporting a family.'),
    ("Purpose", "Drivers pay these costs themselves, so they earn less than the fares suggest."),
    ("Detail", "Workers whose ratings fall too low can be removed, sometimes without speaking to a human."),
    ("Detail", "The court ruled that drivers were workers; c describes California's vote."),
    ("Detail", "Spain's 2021 law treats riders as employees; California voters kept them as contractors."),
    ("Attitude", '"It depends on who\'s doing it": great for some, precarious for others.'),
]
MAIN_IDEA = ("Gig work offers flexibility and easy entry but little security, so governments are debating how to "
             "protect gig workers without destroying the flexibility that attracts them.")
FRAME_KEY = [
    ["How big is it?", "Hard to measure", "Pew 2021: ~16% of US adults ever earned via a platform; mostly extra income"],
    ["Advantage 1: flexibility", "Workers choose when to work", "Parents, students; autonomy = what they value most"],
    ["Advantage 2: easy entry", "No interview or degree", "Just a phone (+ car or bike); students, immigrants, "
     "unemployed"],
    ["Disadvantage 1: insecurity", "No benefits; unpredictable pay", "No vacation, sick pay or pension; drivers pay "
     "fuel, insurance, repairs"],
    ["Disadvantage 2: algorithms", "An app is the boss", "Assigns jobs, sets prices, tracks ratings; low rating → "
     "removed"],
    ["Legal debate: UK, 2021", "Drivers are workers", "Supreme Court: minimum wage + paid vacation for Uber drivers"],
    ["Other approaches", "Different answers", "California 2020: contractors + some benefits; Spain 2021: employees; "
     "EU 2024 rules"],
    ["Conclusion", "Depends on who's doing it", "Great for extra income; precarious for families; protect workers + "
     "keep flexibility"],
]

SPEAK_TITLE = "TV talk show"
SUMMARY_COVER = ("what the gig economy is, two reasons people choose it, two problems, the legal debate, and the "
                 "professor's conclusion.")
HOW_TITLE = "How the talk show works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Guests:</b> read your card and plan a 1-minute statement (4 min). <b>Host:</b> plan your questions.",
    "Each guest speaks for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the Host asks hard questions and guests respond to each other.",
    "The Host announces ONE result (support the law, reject it, or a compromise) and explains it in 30 seconds.",
]
EX_PITCH = ("Example opening: Unlike office workers, <b>I pay for my own fuel and repairs</b>. The more hours I wait "
            "for orders, <b>the less I earn</b>.")
SITUATION = ("A TV talk show is debating a proposed law: delivery and ride-app workers would become employees, with "
             "the minimum wage, sick pay and paid vacation. At the end, the Host announces the result of the debate.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Guest", "Full-time delivery rider",
     "you work 50 hours a week and still struggle to pay rent; after costs, you earn less per hour than the minimum "
     "wage.",
     "you chose this job, and you could look for a regular one."),
    ("Guest", "Student driver",
     "you drive 10 hours a week between classes; as an employee, you might lose the freedom to choose your hours.",
     "you do it only for extra money, so you don't depend on it the way others do."),
    ("Guest", "Platform manager",
     "low prices and fast service depend on flexible workers; making them employees would raise prices and cut jobs.",
     "your company makes huge profits while workers pay for their own fuel and repairs."),
    ("Guest", "Regular customer",
     "you love cheap, fast delivery, but you want the people who serve you to be treated fairly.",
     "would you still use the app if each delivery cost three dollars more?"),
    ("Guest", "Union representative",
     "workers need sick pay and protection from being removed by an algorithm without an explanation.",
     "unions were designed for traditional jobs and may not understand workers who want flexibility."),
]
CHAIR = ("Host", "Talk Show Host",
         "give each guest 1 minute, then ask hard questions: Who really pays for the change? Can workers keep their "
         "flexibility? What would happen to prices?",
         "At the end, announce ONE result (support the law, reject it, or a compromise) and explain it in 30 seconds.")
USEFUL = ("Unlike…, … / Whereas…, … / It's far more… than… / With respect, I disagree… / "
          "Surely we can agree that…")
STAGE4 = [
    'Talk show set-up (3 min): groups of up to six. Read the five "How the talk show works" steps and the example '
    "opening aloud. Hand out the role cards: five guests (Full-time delivery rider, Student driver, Platform manager, "
    "Regular customer, Union representative) and one Talk Show Host. With smaller groups, leave out the Regular "
    "customer first, then the Union representative.",
    "Prep (4 min): guests read their card and prepare a 1-minute statement. The Host prepares questions.",
    "Talk show (8 min): each guest speaks (1 min), then open discussion. The Host must announce one result and "
    "justify it in 30 seconds.",
    "Feedback (2 min): each Host announces the result and the deciding reason.",
]

GRAM_TITLE = "Comparison and contrast"
GRAM_SHORT = "Comparison"
DISC_PROMPT = "Discovery. Underline the words that compare or contrast two things."
DISC_EX = "Example: Riders earn <b>much less than</b> designers."
DISCOVERY = [
    "Whereas a traditional employee has a fixed schedule, a gig worker decides when to log on.",
    "For a student earning extra money, gig work is not nearly as risky as it is for someone supporting a family.",
    "Unlike employees, gig workers usually get no paid vacation or sick days.",
    "Their income is far less predictable than a regular salary.",
    "The more hours drivers spend waiting for customers, the less they earn per hour.",
    "In contrast, California voters decided in 2020 that app drivers would remain independent contractors.",
]
GT_HEAD = ["Structure", "Example"]
GT_ROWS = [
    ["<b>whereas / while</b> + clause", "Employees get sick pay, <b>whereas</b> gig workers don't."],
    ["<b>unlike</b> + noun; <b>In contrast,</b> + sentence", "<b>Unlike</b> employees, they set their hours."],
    ["<b>far / much / slightly</b> + comparative", "Gig income is <b>far less</b> predictable."],
    ["<b>not nearly as / just as</b> + adjective + <b>as</b>", "It's <b>not nearly as</b> secure <b>as</b> a salary."],
    ["<b>The</b> + comparative…, <b>the</b> + comparative…", "<b>The more</b> you work, <b>the more</b> you earn."],
]
PARTB_PROMPT = "Rewrite each pair of sentences as one sentence, using the words in brackets."
PARTB_EX = "Example: Ana has a salary. Leo doesn't. <i>(whereas)</i> → <b>Ana has a salary, whereas Leo doesn't.</b>"
PARTB = [
    "Office workers have a boss. Gig workers are managed by an app. <i>(Unlike)</i>",
    "A salary is very predictable. Gig income is much less predictable. <i>(far)</i>",
    "You drive more hours. You get more tired. <i>(The more…, the more…)</i>",
    "Delivery work is flexible. A factory job isn't flexible. <i>(not nearly as… as)</i>",
    "Spain calls riders employees. California calls them contractors. <i>(while)</i>",
    "Freelance designers earn good money. Delivery riders earn much less. <i>(In contrast)</i>",
]
BUILD_EX = ("Example: than / is / delivery work / more flexible / office work → <b>Delivery work is more flexible than "
            "office work.</b>")
BUILD = [
    "far / gig income / less stable / is / than a salary",
    "the more / you work, / the more / you earn",
    "unlike / gig workers / employees, / have no sick pay",
    "not nearly / as secure / is / as a salary / delivery work",
    "much / riders / earn / less / than designers",
]
KEY_5A = [
    "<i>Whereas</i> (+ clause)",
    "<i>not nearly as risky as</i>",
    "<i>Unlike</i> (+ noun)",
    "<i>far less predictable than</i>",
    "<i>The more…, the less…</i>",
    "<i>In contrast,</i> (+ new sentence)",
]
KEY_5B = [
    "Unlike office workers, gig workers are managed by an app.",
    "Gig income is far less predictable than a salary.",
    "The more hours you drive, the more tired you get.",
    "A factory job is not nearly as flexible as delivery work.",
    "Spain calls riders employees, while California calls them contractors.",
    "Freelance designers earn good money. In contrast, delivery riders earn much less.",
]
KEY_5C = [
    "Gig income is far less stable than a salary.",
    "The more you work, the more you earn.",
    "Unlike employees, gig workers have no sick pay.",
    "Delivery work is not nearly as secure as a salary.",
    "Riders earn much less than designers.",
]
STAGE5 = [
    "Discovery (5 min): students underline the comparison and contrast language in the six lecture extracts in Part A.",
    "Concept check (3 min): ask what follows each linker: <i>whereas / while</i> + clause, <i>unlike</i> + noun, "
    "<i>In contrast</i> + comma + new sentence. Then show how modifiers change strength: <i>slightly less</i> → "
    "<i>much less</i> → <i>far less</i>; <i>not quite as</i> → <i>not nearly as</i>. Drill <i>The more you work, the "
    "more you earn</i> with a clapping rhythm.",
    "Controlled practice (7 min): pairs rewrite the six pairs of sentences in Part B with the words in brackets.",
]

PROF = ("Professor Lindqvist",
        "Some economists predict that within twenty years, most young people will work as freelancers on short "
        "projects instead of having one long-term employer. Some see this as a positive change that gives workers "
        "more freedom and variety. Others fear it will make life less secure. Is this trend positive or negative for "
        "young people? Why?")
POST1 = ("Nadia",
         "I think it's positive. My parents stayed in the same company for thirty years and were often bored. "
         "Freelancing lets young people try different jobs, learn new skills and choose projects they care about.")
POST2 = ("Victor",
         "I see it as negative. Banks don't lend money to people whose income changes every month, so freelancers "
         "find it far more difficult to buy an apartment. Freedom isn't worth much if you can't plan your life.")
MODEL_POST = (
    "Nadia and Victor both describe real experiences, but I think the outcome depends on the skills a young person "
    "has. A software developer with valuable skills can choose clients and charge high rates, whereas a delivery "
    "rider has far less power to negotiate. In other words, the more in demand your skills are, the more freedom "
    "freelancing gives you. Admittedly, even skilled freelancers face precarious months without work. However, the "
    "bigger problem is that, unlike employees, most freelancers receive no benefits at all. So governments should "
    "make health insurance and pensions available to everyone, not only to people with employers. That way, young "
    "people could enjoy the flexibility of freelance work without risking their future."
)
MODEL_WHY = ("Why it scores well: a new idea (it depends on skills; benefits shouldn't depend on employers) instead of "
             "simply choosing Nadia or Victor; four comparison structures (<i>whereas, far less, the more…, the "
             "more…, unlike</i>); a concession (<i>Admittedly… However</i>); lesson terms (<i>precarious, benefits, "
             "freelance</i>).")

EMAIL = ("Last night, you ordered dinner through a food delivery app. It arrived an hour late and cold, and the rider "
         "told you the app had sent him to three restaurants at once. Write an email to the app's customer service "
         "team. In your email:",
         ["describe what happened",
          "explain why you don't blame the rider",
          "suggest one change the app should make"],
         "Customer Service Team")

TOPIC_ROW = "The gig economy: is working for an app a new kind of freedom or a new kind of insecurity?"
GRAMMAR_ROW = ("Comparison and contrast: <i>whereas, while, unlike, in contrast; far / much / slightly + comparative; "
               "not nearly as… as; the more…, the more…</i>")
AIMS = ("By the end of the lesson, students can take structured notes on a 4-minute sociology lecture, summarize it in "
        "60 seconds, use 10 topic words with correct collocations, compare and contrast ideas precisely with linkers "
        "and modified comparatives, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the rhythm of <i>the more…, the less…</i> and the stress on <i>far</i> in <i>far less</i>"
HW_SETUP = ("Elicit language for complaining politely (<i>I was disappointed to find that…, I would appreciate it "
            "if…</i>) and one change that would make the app fairer to riders.")

LECTURE_TITLE = "Your Boss Is an App"
SPEAKER = "Professor (male), introductory sociology of work class."
LECTURE_START = "Okay, let's start."
SECOND_HALF = ("insecurity, algorithms and the law", "But there's another side.")
LECTURE = [
    "Okay, let's start. How many of you have ordered food or a ride through an app this month? Most of you. The "
    "person who brought you that food was probably part of what we call the gig economy. Today I want to look at what "
    "it is, why people choose it, and why governments around the world are arguing about it.",
    "The word gig comes from music: a musician plays a gig, gets paid, and moves on to the next one. In the gig "
    "economy, people do short tasks, like delivering a meal, driving a passenger or designing a logo, and they're "
    "paid per task through an online platform. Companies like Uber, which launched its service in 2010, made the "
    "model famous.",
    "How big is it? It's hard to measure, because many people do gig work only occasionally. But a 2021 survey by "
    "the Pew Research Center found that about sixteen percent of American adults had earned money through an online "
    "gig platform at some point. For some, it's a full-time job; for most, it's extra income.",
    "So why do people choose it? The first reason is flexibility. Whereas a traditional employee has a fixed "
    "schedule, a gig worker decides when to log on. A parent can work while the children are at school; a student "
    "can work between exams. Many gig workers say this autonomy is the thing they value most.",
    "The second reason is easy entry. You don't need a job interview or a degree, just a phone and, for some jobs, a "
    "car or a bike. For a student earning extra money, gig work is not nearly as risky as it is for someone "
    "supporting a family. It can also help immigrants and people who have been unemployed get a foot in the door.",
    "But there's another side. Unlike employees, gig workers usually get no paid vacation or sick days. They also "
    "get no pension and, in many countries, no health insurance from the company. Their income is far less "
    "predictable than a regular salary. And costs add up: drivers pay for their own fuel, insurance and repairs. The "
    "more hours drivers spend waiting for customers, the less they earn per hour.",
    "Gig workers also deal with a new kind of boss: the algorithm. An app decides who gets each job, sets the price "
    "and tracks customer ratings. Workers whose ratings fall too low can be removed from the platform, sometimes "
    "without ever speaking to a human being.",
    "This raises a legal question: are gig workers independent contractors or employees? Courts have given different "
    "answers. In 2021, the UK Supreme Court ruled that Uber drivers were workers, entitled to the minimum wage and "
    "paid vacation. In contrast, California voters decided in 2020 that app drivers would remain independent "
    "contractors. They did, however, get some new benefits. Spain went the other way, passing a law in 2021 that "
    "treats delivery riders as employees, and in 2024, the European Union agreed on rules that make it easier for "
    "platform workers to be recognized as employees.",
    "So, is gig work good or bad? I'd say it depends on who's doing it. For people who want extra income and freedom, "
    "it can be a great option. For people who depend on it to support a family, it can be precarious. The challenge "
    "for governments is to protect workers without destroying the flexibility that attracts them in the first place.",
]
SUMMARY_MODEL = (
    "The lecture was about the gig economy, where people do short tasks, like deliveries or rides, and are paid per "
    "task through an app. About sixteen percent of American adults have earned money this way. The professor gave two "
    "advantages: flexibility, since workers decide when to log on, and easy entry, since no interview or degree is "
    "needed. However, unlike employees, gig workers usually get no benefits, their income is far less predictable, and "
    "an algorithm acts as their boss. Courts and governments disagree: the UK and Spain treat them more like "
    "employees, whereas California kept them as contractors. He concluded that whether gig work is good depends on "
    "who is doing it."
)
REPEAT = [
    "Your boss is an app.",
    "Gig workers decide when to log on.",
    "Their income is far less predictable than a salary.",
    "Unlike employees, they usually get no paid vacation.",
    "The more hours drivers spend waiting, the less they earn per hour.",
    "The court ruled that the drivers were entitled to the minimum wage.",
    "The challenge is to protect workers without destroying the flexibility they value.",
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
