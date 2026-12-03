"""The Gig Economy — is working for an app a new kind of freedom or a new kind of insecurity? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Gig_Economy_Student_Pack.pdf
  advanced/Gig_Economy_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/gig_economy.py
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
NOTES_EX = ("Definition", "short tasks, paid per task through an online <b>platform</b>")
NOTES = [
    ("Famous example", "Uber launched its service in @1"),
    ("How big", "for most people, gig work = @2 income"),
    ("Reason 1", "a parent can work while the children are at @3"),
    ("Reason 2", "no job interview or @4 needed, just a phone"),
    ("Problems", "no paid vacation or @5 days<br>no @6 and, in many countries, no health insurance"),
    ("The algorithm", "the app decides who gets each job, sets the @7 and tracks customer @8"),
    ("The legal debate", "California: voters decided in @9 to keep drivers as contractors"),
    ("Conclusion", "protect workers without destroying the @10"),
]
LISTEN_KEY = [
    ("2010", "Uber, which launched its service in 2010"),
    ("extra", "for most, it's extra income"),
    ("school", "a parent can work while the children are at school"),
    ("degree", "you don't need a job interview or a degree"),
    ("sick", "no paid vacation or sick days"),
    ("pension", "they also get no pension"),
    ("price", "an app decides who gets each job, sets the price"),
    ("ratings", "and tracks customer ratings"),
    ("2020", "California voters decided in 2020 that app drivers would remain independent contractors"),
    ("flexibility", "without destroying the flexibility that attracts them"),
]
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

SPEAK_TITLE = "TV talk show"
SUMMARY_COVER = ("what the gig economy is, two reasons people choose it, two problems, the legal debate, and the "
                 "professor's conclusion.")
HOW_TITLE = "How the talk show works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Guests:</b> read your card and plan a 1-minute statement (2 min). <b>Host:</b> plan your questions.",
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
    'Talk show set-up (2 min): groups of up to six. Read the five "How the talk show works" steps and the example '
    "opening aloud. Hand out the role cards: five guests (Full-time delivery rider, Student driver, Platform manager, "
    "Regular customer, Union representative) and one Talk Show Host. With smaller groups, leave out the Regular "
    "customer first, then the Union representative.",
    "Prep (2 min): guests read their card and prepare a 1-minute statement. The Host prepares questions.",
    "Talk show (7 min): each guest speaks (1 min), then open discussion. The Host must announce one result and "
    "justify it in 30 seconds.",
    "Feedback (1 min): each Host announces the result and the deciding reason.",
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
    "you earn / the more / you work, / the more",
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
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute sociology lecture, summarize it in "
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

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why):
    return {"q": q, "a": a, "p": p, "quote": quote, "why": why}


READ_TITLE = "The Platform and the Researchers"
READ_SUB = "What a decade of studies has found about gig work"
READ = [
    ("A", "When app-based work spread rapidly in the 2010s, it was often described as something entirely new. "
          "Historians were less sure. In the nineteenth century, many workers were hired by the day at ports and "
          "building sites, and textile workers were often paid per piece rather than per hour. What is new, "
          "researchers argue, is not insecure work itself but the technology that organizes it, which allows a "
          "single company to coordinate millions of workers it never meets. That technology has also produced huge "
          "amounts of data, which has made gig work one of the most closely studied forms of employment." " Researchers can now study how millions of workers respond to changes in pay or rules, something "
          "that was difficult in earlier eras."),
    ("B", "Early research was largely optimistic. In 2015, the economists Jonathan Hall and Alan Krueger analyzed "
          "data supplied by Uber and surveyed its drivers in the United States. They found that most drivers valued "
          "the ability to choose their own hours and that many used driving to add to income from another job. "
          "Critics later noted that the study had been commissioned by the company, although the authors defended "
          "their methods." " Later independent studies broadly agreed that drivers valued flexibility, but also found that their "
          "earnings after costs were often low. The findings were widely reported and helped shape the image of gig work as a flexible "
          "side job."),
    ("C", "Other researchers looked more closely at how the work is managed. The ethnographer Alex Rosenblat spent "
          "several years interviewing drivers and reading their online forums. In her 2018 book, she described how "
          "the app's algorithm assigns rides, adjusts prices and sends messages encouraging drivers to keep working, "
          "without any human manager being involved. She concluded that drivers' freedom was more limited than the "
          "language of flexibility suggested, because the most important decisions were made by software they could "
          "not see or question." " Drivers who rejected too many rides, for example, could find themselves offered fewer jobs."),
    ("D", "The sociologist Juliet Schor reached a more mixed conclusion. Her team interviewed workers on several "
          "different platforms and found that experiences depended largely on how much a person needed the money. "
          "Those who used gig work to earn extra income were generally satisfied, while those who relied on it as "
          "their main source of income reported more stress and lower earnings. The same app, in other words, could "
          "be a convenient side job for one person and a trap for another. Both groups, Schor noted, were often "
          "doing exactly the same work." " Schor argued that platforms should therefore be judged by how they treat their most dependent workers."),
    ("E", "Some researchers have moved from studying platforms to rating them. Since 2018, the Fairwork project, led "
          "by Mark Graham at the University of Oxford, has scored platforms in dozens of countries against five "
          "principles: fair pay, fair conditions, fair contracts, fair management and fair representation. "
          "Platforms receive a score out of ten each year, and the project publishes the results, hoping that public "
          "pressure will encourage companies to improve. In the early reports, many well-known platforms scored very "
          "low."),
    ("F", "Governments have begun to respond with very different laws. In 2021, Spain passed a law that treats food "
          "delivery riders as employees rather than independent contractors. In 2023, the Indian state of Rajasthan "
          "created a welfare fund for gig workers, paid for by a small fee on each transaction. And in 2024, the "
          "European Union approved a directive that assumes platform workers are employees unless the company can "
          "prove otherwise. The research, it seems, has helped to shape the rules, even if no country has yet found "
          "an answer that satisfies everyone." " Several of the new laws are still being challenged in court."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("Some nineteenth-century workers were paid per piece rather than per hour.", "TRUE"),
     "items": [
         I("According to researchers, insecure work first appeared with app-based platforms.", "FALSE", "A",
           "What is new, researchers argue, is not insecure work itself",
           "Researchers say insecure work is old; only the technology is new."),
         I("Hall and Krueger's study was commissioned by Uber.", "TRUE", "B",
           "the study had been commissioned by the company", "<i>The company</i> refers to Uber."),
         I("Rosenblat worked as a driver herself during her research.", "NOT GIVEN", "C",
           "spent several years interviewing drivers and reading their online forums",
           "We know her methods, but not whether she ever drove."),
         I("Schor's team studied workers on only one platform.", "FALSE", "D",
           "interviewed workers on several different platforms", "<i>Several</i> platforms, not one."),
         I("The Fairwork ratings have caused several platforms to raise pay.", "NOT GIVEN", "E",
           "hoping that public pressure will encourage companies to improve",
           "The project <i>hopes</i> for improvement; the passage does not say whether pay rose."),
     ]},
    {"type": "features",
     "people": [("A", "Jonathan Hall and Alan Krueger"), ("B", "Alex Rosenblat"), ("C", "Juliet Schor"),
                ("D", "Mark Graham")],
     "ex": ("used data provided by a platform company", "A"),
     "items": [
         I("argued that software, not a person, manages the workers", "B", "C",
           "without any human manager being involved",
           "Graham (D) rates management, but the argument about the algorithm is Rosenblat's."),
         I("found that satisfaction depended on how much a worker needed the income", "C", "D",
           "experiences depended largely on how much a person needed the money",
           "Hall and Krueger (A) found drivers valued flexibility, not differences by need."),
         I("leads a project that gives platforms an annual score", "D", "E",
           "Platforms receive a score out of ten each year", "No other researcher rates platforms."),
         I("found that many drivers drove in addition to another job", "A", "B",
           "many used driving to add to income from another job",
           "Schor (C) also discusses extra income, but across several platforms, not drivers specifically."),
     ]},
    {"type": "table", "title": "Government responses to gig work", "limit": "TWO WORDS AND/OR A NUMBER",
     "head": ["Place", "Year", "Law"], "widths": ["22%", "12%", "66%"],
     "rows": [["Spain", "{0}", "Food delivery riders are treated as {1}, not independent contractors"],
              ["Rajasthan, India", "2023", "A {2} for gig workers, paid for by a small fee on each {3}"],
              ["European Union", "{4}", "Platform workers are assumed to be employees unless the company proves otherwise"]],
     "ex": "2021",
     "items": [
         I("", "employees", "F", "treats food delivery riders as employees", "<i>Contractors</i> is what they are not."),
         I("", "welfare fund", "F", "created a welfare fund for gig workers", "<i>Fund</i> alone is incomplete."),
         I("", "transaction", "F", "a small fee on each transaction", "<i>Fee</i> is already given in the table."),
         I("", "2024", "F", "And in 2024, the European Union approved a directive",
           "2021 and 2023 belong to Spain and Rajasthan."),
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
COVER = {'about': 'Delivery riders, ride-hailing drivers and freelance designers often find their work through apps rather than traditional employers. This is the gig economy: short, flexible jobs paid task by task. For some people it offers freedom and extra income; for others it means low pay, no sick leave and an algorithm for a boss. Governments around the world are still deciding how to treat these workers. In this lesson you will explore the benefits and costs of gig work and who should protect the people who do it.', 'facts': [('A word from jazz', 'In the 1920s, jazz musicians used gig to mean a single paid performance, long before it meant app-based work.', 'Merriam-Webster, history of “gig.”'),
    ('A machine with a person inside', 'Amazon Mechanical Turk, a site for small online tasks, is named after an 18th-century chess “machine” that secretly hid a human player.', 'Amazon Mechanical Turk, about page.'),
    ('Free lances', 'The word freelance was popularized by the 1819 novel <i>Ivanhoe</i>, in which free lances are knights who fight for whoever pays them.', 'Oxford and Merriam-Webster etymology of “freelance.”'),
    ('Millions more to come', 'An Indian government think tank estimated 7.7 million gig workers in India in 2020–21 and predicted 23.5 million by 2029–30.', "NITI Aayog report on India's gig and platform economy, 2022.")], 'words': [('ethnographer', 'n.', '/eθˈnɑː.ɡrə.fɚ/', 'a researcher who studies people by spending time with them', 'The ethnographer lived in the village for a year.'),
    ('sociologist', 'n.', '/ˌsoʊ.siˈɑː.lə.dʒɪst/', 'a person who studies how society and groups work', 'A sociologist studied how families use money.'),
    ('assign', 'v.', '/əˈsaɪn/', 'to give someone a job or task', 'The manager assigned each worker a different area.'),
    ('adjust', 'v.', '/əˈdʒʌst/', 'to change something slightly to make it work better', 'The app adjusts prices when demand is high.'),
    ('platform', 'n.', '/ˈplæt.fɔːrm/', 'a website or app that connects users, sellers or workers', 'The platform connects drivers with passengers.'),
    ('rider', 'n.', '/ˈraɪ.dɚ/', 'a person who delivers things on a bike or motorcycle', 'The rider brought our pizza in twenty minutes.'),
    ('welfare', 'n.', '/ˈwel.fer/', 'help, such as money or care, for people who need it', "The fund pays for workers' welfare when they are sick."),
    ('directive', 'n.', '/dɪˈrek.tɪv/', 'an official instruction, especially from the European Union', 'The new EU directive protects online workers.')], 'think': ['Have you or someone you know done gig work? What was it like?', 'Would you prefer a flexible job with no benefits or a fixed job with benefits? Why?']}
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
