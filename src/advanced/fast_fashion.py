"""Fast Fashion — what is the true cost of a cheap T-shirt? — Advanced (B2+/C1) TOEFL lesson.

Builds:
  advanced/Fast_Fashion_Student_Pack.pdf
  advanced/Fast_Fashion_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/fast_fashion.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lesson_kit import (header, sec, part, L, kcard, nlist, stage, build,
                        ws, ex, wordbox, tbl, note, kgrid, pair)

LEVEL, PILL = "Advanced", "B2+ / C1"

# ═════════════════════════════ LESSON CONTENT ═══════════════════════════════

SLUG = "Fast_Fashion"
TOPIC = FOOT_TOPIC = "Fast Fashion"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — what is the true cost of a cheap T-shirt?"

INTERVIEW = [
    "How often do you buy new clothes? Where do you usually buy them?",
    "Describe a piece of clothing you have owned for a long time. Why have you kept it?",
    "Some people say second-hand clothes are the best choice for the environment. Do you agree? Why?",
    "Would you pay more for clothes if you knew the workers were paid fairly? Why or why not?",
    "Do you think social media influences what people wear? Give an example.",
]
SHORT_QS = "1, 3 and 4"

VOCAB = [
    ("disposable", "c"), ("garment", "h"), ("landfill", "a"), ("synthetic", "f"), ("durable", "j"),
    ("overconsumption", "e"), ("supply chain", "b"), ("ethical", "i"), ("recycle", "d"), ("boycott", "g"),
]
DEFS = {
    "a": "a place where waste is buried under the ground",
    "b": "all the companies and steps involved in making and delivering a product",
    "c": "designed to be thrown away after a short time",
    "d": "to treat used materials so that they can be used again",
    "e": "buying or using more than you need",
    "f": "made by people from chemicals, not from natural materials",
    "g": "to refuse to buy something as a protest",
    "h": "a piece of clothing",
    "i": "morally right and fair",
    "j": "able to last a long time without getting damaged",
}
EX0 = ("trend", "a new style or fashion that many people follow")
BOX = ["disposable", "garment", "landfill", "synthetic", "durable", "overconsumption", "supply chain", "ethical",
       "recycle", "boycott"]
STRUCK = "boycott"
EX2B = "Example: After the factory disaster, some customers decided to <b>boycott</b> the brand."
PARA = (
    "Fast fashion has made clothing almost {1}: many shoppers wear an item only a few times before throwing it away. "
    "The average {2} is now kept for about half as long as it was in 2000. More than half of our clothes are made "
    "from {3} fibers such as polyester, which release tiny pieces of plastic when they are washed. Very little old "
    "clothing is collected so that factories can {4} it into new clothes; most of it ends up in a {5} or is burned. "
    "Critics say the real problem is {6}: we simply buy too much. They encourage shoppers to choose {7} clothes that "
    "last for years and to buy from {8} brands that pay workers fairly. To do this, brands must know what happens at "
    "every stage of their {9}, from the cotton farm to the store."
)
PARA_KEY = ["disposable", "garment", "synthetic", "recycle", "landfill", "overconsumption", "durable", "ethical",
            "supply chain"]
KEY2B_WHY = ("1 vs 7: <i>disposable</i> = thrown away quickly; <i>durable</i> = lasts for years. 5: <i>ends up in a "
             "___</i> needs a place (landfill).")
PRON = ("<i>garment</i> /ˈɡɑrmənt/, <i>synthetic</i> /sɪnˈθɛtɪk/, <i>durable</i> /ˈdʊrəbəl/, "
        "<i>disposable</i> /dɪˈspoʊzəbəl/")
CLUE = ("Point out the clues that decide each gap: <i>the average ___ is now kept</i> needs a noun for one item of "
        "clothing (garment); <i>the real problem is ___: we simply buy too much</i> needs a noun (overconsumption).")

PRE_Q = "Before you listen. What problems might cheap, fashionable clothes cause? Write two ideas."
NOTE_ORDER = ("The lecture follows the order of the rows below: first a definition, then the growth of production, "
              "three environmental costs, the human cost, why people buy, solutions and the conclusion.")
PRONOUN = "he"
EX_ROW = ("Example:<br>Definition", "cheap, trendy clothes made very fast", "design to store in 2–3 weeks; thousands "
          "of new items online daily")
FRAME_ROWS = ["Growth of production", "Cost 1: water", "Cost 2: emissions and plastic", "Cost 3: waste",
              "Human cost: Rana Plaza", "Why people keep buying", "Solutions", "Professor's conclusion"]
QS = [
    ("What is the lecture mainly about?",
     ["How to start a fashion brand",
      "The history of cotton farming",
      "The environmental and human costs of fast fashion",
      "Why polyester is better than cotton"]),
    ("According to the professor, what has changed most about fashion?",
     ["People have stopped following trends.",
      "The speed at which new clothes are produced and sold",
      "Clothes have become more expensive.",
      "Most clothes are now made in Europe."]),
    ("What happened to clothing production between 2000 and 2014?",
     ["It roughly doubled.", "It fell by half.", "It stayed the same.", "It moved to Chile."]),
    ("Why does the professor compare the water used for a T-shirt to what one person drinks?",
     ["To make a large number easier to understand",
      "To argue that people should drink less water",
      "To show that cotton is a healthy crop",
      "To criticize the United Nations"]),
    ("What does the professor say about washing synthetic clothes?",
     ["It makes them last longer.",
      "It uses more water than making cotton.",
      "It is safe for rivers and oceans.",
      "It releases tiny plastic fibers."]),
    ("How much of the material used to make clothing is recycled into new clothing?",
     ["About half", "Less than one percent", "About ten percent", "Almost all of it"]),
    ("What can be inferred about the Rana Plaza disaster?",
     ["It was caused by an earthquake.",
      "Workers had refused to enter the building.",
      "It might have been prevented if warnings had been taken seriously.",
      "No clothing brands were connected to it."]),
    ("According to the professor, why do people keep buying fast fashion?",
     ["The clothes are cheap, and social media keeps showing new styles.",
      "The clothes last a long time.",
      "Governments encourage it.",
      "Second-hand clothes are hard to find."]),
    ("What did the European Union agree to in 2024?",
     ["A tax on all cotton clothing",
      "A ban on synthetic fibers",
      "A limit on how many clothes people can buy",
      "A ban on large companies destroying unsold clothes"]),
    ("What is the professor's main conclusion?",
     ["Recycling technology will solve the problem.",
      "The most sustainable choice is to buy less and keep clothes longer.",
      "Fashion brands should move their factories to Europe.",
      "Consumers can do nothing; only governments can act."]),
]
KEY_3D = ["c", "b", "a", "a", "d", "b", "c", "a", "d", "b"]
WHY_3D = [
    ("Main idea", "a, b and d are not discussed; cotton is only one example."),
    ("Detail", '"What has changed is the speed": new designs reach stores in two or three weeks.'),
    ("Detail", "Production roughly doubled, while each item was kept about half as long."),
    ("Purpose", "2,700 liters is hard to picture; two and a half years of drinking makes it concrete."),
    ("Detail", "Synthetic clothes shed tiny plastic fibers that reach rivers and oceans."),
    ("Detail", "Less than 1%; most is buried in landfills or burned."),
    ("Inference", "Cracks had appeared the day before, but workers were told to return."),
    ("Detail", '"The reason we keep buying is that the clothes are so cheap," plus social media.'),
    ("Detail", "A ban on large companies destroying unsold clothes and shoes."),
    ("Main idea", '"All we need to do is buy less and keep our clothes longer." Recycling alone (a) won\'t work.'),
]
MAIN_IDEA = ("Fast fashion has made clothes cheap and disposable, with serious costs for water, the climate, waste and "
             "workers, so the best solution is to buy less and keep clothes longer.")
FRAME_KEY = [
    ["Growth of production", "Production exploded", "~Doubled 2000–2014; each item kept about half as long"],
    ["Cost 1: water", "Cotton is thirsty", "~2,700 liters per T-shirt (2.5 years of drinking); dry regions"],
    ["Cost 2: emissions and plastic", "Big climate + plastic impact", "UN: 2–8% of global emissions; over half "
     "synthetic; washing sheds fibers"],
    ["Cost 3: waste", "Almost nothing recycled", "Under 1% → new clothes; landfills, burning; Atacama Desert piles"],
    ["Human cost: Rana Plaza", "Unsafe, low-paid work", "Bangladesh, April 2013; 1,100+ killed; cracks ignored; safety "
     "agreement"],
    ["Why people keep buying", "Cheap + social media", "Small burst of pleasure; same outfit twice feels "
     "embarrassing"],
    ["Solutions", "Laws, repair, second-hand", "EU 2024: no destroying unsold clothes; repairs, take-back; "
     "second-hand growing"],
    ["Conclusion", "Buy less, keep longer", "Recycling won't solve it alone; best garment is already in your closet"],
]

SPEAK_TITLE = "Brand crisis meeting"
SUMMARY_COVER = ("what fast fashion is, two environmental costs, the human cost, why people keep buying, and the "
                 "professor's conclusion.")
HOW_TITLE = "How the crisis meeting works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Managers:</b> read your card and plan a 1-minute proposal (4 min). <b>CEO:</b> plan your questions.",
    "Each manager speaks for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the CEO asks hard questions and managers respond to each other.",
    "The CEO chooses ONE main response and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: What customers want right now <b>is honesty</b>. It's <b>our silence</b> that is hurting "
            "us, not the video itself.")
SITUATION = ("A video showing workers in one of your suppliers' factories working 14-hour days has gone viral, and "
             "your clothing brand's sales are falling. The management team must choose ONE main response this week.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Manager", "Head of PR: apologize + audit",
     "a fast, honest apology shows customers you care, and an independent audit proves you're serious.",
     "an apology without real change may make customers even angrier."),
    ("Manager", "Head of production: switch factories",
     "moving orders to certified factories ends the problem quickly and protects the brand.",
     "thousands of workers at the old factory could lose their jobs."),
    ("Manager", "Finance director: fund higher wages",
     "paying suppliers a little more so they can raise wages fixes the cause, not just the image.",
     "prices would rise, and your most price-sensitive customers may shop elsewhere."),
    ("Manager", "Head of design: a slower collection",
     "a smaller collection of durable clothes shows that the brand is changing its whole business model.",
     "it takes months and doesn't answer the scandal directly."),
    ("Manager", "Head of marketing: publish the supply chain",
     "listing every factory online lets journalists and customers check the brand's claims for themselves.",
     "it gives information to competitors and could invite even more criticism."),
]
CHAIR = ("Chair", "Chief Executive (CEO)",
         "give each manager 1 minute, then ask hard questions: Will customers believe us? What does it cost? Does it "
         "actually help the workers?",
         "At the end, choose ONE main response and explain your decision in 30 seconds.")
USEFUL = ("What we need is… / It's… that matters / The reason… is that… / I understand, but… / "
          "The bottom line is…")
STAGE4 = [
    'Meeting set-up (3 min): groups of up to six. Read the five "How the crisis meeting works" steps and the example '
    "opening aloud. Hand out the role cards: five managers (PR, Production, Finance, Design, Marketing) and one CEO. "
    "With smaller groups, leave out Design first, then Marketing.",
    "Prep (4 min): managers read their card and prepare a 1-minute proposal. The CEO prepares questions.",
    "Meeting (8 min): each manager speaks (1 min), then open discussion. The CEO must choose one main response and "
    "justify it in 30 seconds.",
    "Feedback (2 min): each CEO announces the decision and the deciding reason.",
]

GRAM_TITLE = "Cleft sentences for emphasis"
GRAM_SHORT = "Cleft sentences"
DISC_PROMPT = "Discovery. Underline the words that create emphasis. Circle the information in focus."
DISC_EX = "Example: <b>What</b> surprised me <b>was</b> the price."
DISCOVERY = [
    "What has changed is the speed.",
    "It's not the price of a single T-shirt that worries environmental scientists; it's the number we buy.",
    "What happens to most of these clothes is even more worrying.",
    "It was the collapse of the Rana Plaza building in 2013 that forced the world to pay attention.",
    "The reason we keep buying is that the clothes are so cheap.",
    "All we need to do is buy less and keep our clothes longer.",
]
GT_HEAD = ["Pattern", "Example"]
GT_ROWS = [
    ["<b>What</b> + clause + <b>is / was</b> + focus", "<b>What</b> worries me <b>is</b> the waste."],
    ["<b>It is / was</b> + focus + <b>that / who</b> + clause", "<b>It was</b> the price <b>that</b> surprised me."],
    ["<b>The reason (why)</b> + clause + <b>is that</b> + clause", "<b>The reason</b> we buy more <b>is that</b> it's cheap."],
    ["<b>All</b> + clause + <b>is / was</b> + focus", "<b>All</b> we need to do <b>is</b> buy less."],
    ["<b>The thing / place / person</b> + clause + <b>is</b>", "<b>The thing</b> I hate <b>is</b> the plastic."],
]
PARTB_PROMPT = "Rewrite each sentence to emphasize the underlined words. Begin with the words in brackets."
PARTB_EX = ("Example: The <u>low price</u> attracts shoppers. <i>(What)</i> → <b>What attracts shoppers is the low "
            "price.</b>")
PARTB = [
    "<u>Polyester</u> releases microplastics when we wash it. <i>(It's)</i>",
    "Workers need <u>safe buildings</u>. <i>(What)</i>",
    "I buy cheap clothes <u>because I'm a student</u>. <i>(The reason)</i>",
    "The factory collapsed <u>in 2013</u>. <i>(It was)</i>",
    "We only need to <u>repair our clothes</u>. <i>(All)</i>",
    "I don't like <u>the waste</u>. <i>(The thing)</i>",
]
BUILD_EX = "Example: what / is / the waste / worries me → <b>What worries me is the waste.</b>"
BUILD = [
    "what / is / the speed / has changed",
    "it was / that / the collapse / changed everything",
    "the reason / is that / we buy more / it's cheap",
    "all / we need to do / is / buy less",
    "it's / polyester / that / causes microplastics",
]
KEY_5A = [
    "<i>What… is</i>; focus: <i>the speed</i>",
    "<i>It's not… that…; it's…</i>; focus: <i>the number we buy</i>",
    "<i>What… is</i>; focus: <i>even more worrying</i>",
    "<i>It was… that</i>; focus: <i>the collapse…</i>",
    "<i>The reason… is that</i>; focus: <i>the clothes are so cheap</i>",
    "<i>All… is</i>; focus: <i>buy less and keep our clothes longer</i>",
]
KEY_5B = [
    "It's polyester that releases microplastics when we wash it.",
    "What workers need is safe buildings.",
    "The reason I buy cheap clothes is that I'm a student.",
    "It was in 2013 that the factory collapsed.",
    "All we need to do is repair our clothes.",
    "The thing I don't like is the waste.",
]
KEY_5C = [
    "What has changed is the speed.",
    "It was the collapse that changed everything.",
    "The reason we buy more is that it's cheap.",
    "All we need to do is buy less.",
    "It's polyester that causes microplastics.",
]
STAGE5 = [
    "Discovery (5 min): students underline the cleft structures in the six lecture extracts in Part A and circle the "
    "information in focus.",
    "Concept check (3 min): write <i>The speed has changed</i> and <i>What has changed is the speed</i>. Ask \"Which "
    'one sounds like the speaker is correcting an idea or building suspense?" (the second: it delays and highlights '
    "<i>the speed</i>). Show the <i>It was… that</i> pattern with sentence 4, and point out that the verb after a "
    "<i>What…</i> clause is usually singular: <i>What we need <b>is</b> new laws.</i>",
    "Controlled practice (7 min): pairs rewrite the six sentences in Part B, emphasizing the underlined words.",
]

PROF = ("Professor Andersson",
        "Some politicians have proposed a special tax on ultra-cheap clothing, such as T-shirts that cost less than "
        "five dollars, to pay for recycling and to discourage overconsumption. Supporters say cheap clothes don't "
        "reflect their real environmental cost. Critics say the tax would hurt low-income families the most. Should "
        "governments tax very cheap clothing? Why or why not?")
POST1 = ("Hana",
         "Yes. If clothes are almost free, people treat them as disposable. A tax would make shoppers think twice, and "
         "it would pay for recycling, which is exactly what the industry needs.")
POST2 = ("Diego",
         "No. For many families, cheap clothes aren't a luxury; they're a necessity, especially for growing children. "
         "It's the big brands that should pay, not the poorest customers.")
MODEL_POST = (
    "Hana and Diego both make convincing points, but I think what matters most is who pays and how the money is used. "
    "It's the companies that design clothes to be disposable that should carry the cost, so I would place the tax on "
    "producers, not at the checkout. The money could then fund free repair centers and school-uniform exchanges, so "
    "low-income families would actually benefit. Admittedly, companies might pass part of the tax on to customers. "
    "However, the reason fast fashion is so cheap is that its real costs are paid by workers and the environment. A "
    "tax on producers would push brands to design more durable garments, and that would help everyone in the long run."
)
MODEL_WHY = ("Why it scores well: a new idea (tax the producers and use the money for repairs and exchanges) instead "
             "of simply choosing Hana or Diego; three cleft sentences (<i>what matters most is…, It's the companies… "
             "that…, the reason… is that…</i>); a concession (<i>Admittedly… However</i>); lesson terms "
             "(<i>disposable, durable, garments</i>).")

EMAIL = ("Three weeks ago, you bought a jacket from an online fashion store. The zipper broke after you had worn it only "
         "twice, and the store's website doesn't mention repairs. Write an email to the store's customer service "
         "team. In your email:",
         ["describe the problem with the jacket",
          "ask whether the store offers a repair or a replacement",
          "suggest one way the store could make its clothes last longer"],
         "Customer Service Team")

TOPIC_ROW = "Fast fashion: what is the true cost of a cheap T-shirt?"
GRAMMAR_ROW = ("Cleft sentences for emphasis: <i>What… is…; It is / was… that…; The reason… is that…; "
               "All… is…</i>")
AIMS = ("By the end of the lesson, students can take structured notes on a 4-minute environmental studies lecture, "
        "summarize it in 60 seconds, use 10 topic words with correct collocations, emphasize key information with "
        "cleft sentences, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the stress on the focus word in each cleft sentence (<i>What has changed is the <b>speed</b></i>)"
HW_SETUP = ("Elicit polite complaint language (<i>I was disappointed to find that…, I would be grateful if…</i>) and "
            "one way stores could make clothes last longer.")

LECTURE_TITLE = "The True Cost of a Cheap T-Shirt"
SPEAKER = "Professor (male), introductory environmental studies class."
LECTURE_START = "Good afternoon."
SECOND_HALF = ("waste, workers and solutions", "What happens to most of these clothes is even more worrying.")
LECTURE = [
    "Good afternoon. Take a look at the label on your shirt. Where was it made, and how much did you pay for it? Today "
    "we're talking about fast fashion: cheap, trendy clothing that's designed, produced and sold very quickly. People "
    "have always followed trends. What has changed is the speed. Some brands now move a new design from the drawing "
    "board to the store in two or three weeks, and some online stores add thousands of new items every day.",
    "The result has been an explosion in production. According to one widely cited estimate, the number of garments "
    "produced worldwide roughly doubled between 2000 and 2014. At the same time, people kept each item for about half "
    "as long. It's not the price of a single T-shirt that worries environmental scientists; it's the number we buy.",
    "So what is the true cost of a cheap T-shirt? Let's start with water. Cotton is a thirsty crop. Making one cotton "
    "T-shirt can take around two thousand seven hundred liters of water, roughly what one person drinks in two and a "
    "half years. And much of that cotton is grown in regions that are already short of water.",
    "Then there are emissions and plastic. Estimates vary widely, but the United Nations suggests that the fashion "
    "industry produces between two and eight percent of global greenhouse gas emissions. And more than half of our "
    "clothes are now made from synthetic fibers like polyester, which is a form of plastic. Every time we wash these "
    "clothes, they shed tiny plastic fibers that end up in rivers and oceans.",
    "What happens to most of these clothes is even more worrying. Less than one percent of the material used to make "
    "clothing is recycled into new clothing. Most of it is buried in landfills or burned. In Chile's Atacama Desert, "
    "there are huge piles of unwanted clothes from around the world, visible even in satellite images.",
    "There's also a human cost. Many garments are made in countries like Bangladesh, Vietnam and Cambodia, where wages "
    "are low. In April 2013, an eight-story building called Rana Plaza, near Dhaka, collapsed. It housed several "
    "clothing factories, and more than eleven hundred workers were killed. Cracks had appeared in the building the day "
    "before, but workers were told to return. It was the collapse of the Rana Plaza building in 2013 that forced the "
    "world to pay attention. Afterward, many brands signed an agreement to make factories safer.",
    "So why do we keep buying? The reason we keep buying is that the clothes are so cheap. Social media also shows us "
    "new styles constantly, and buying a new top gives a small burst of pleasure. For many young people, wearing the "
    "same outfit twice in photos can even feel embarrassing.",
    "What can be done? Some governments are acting. In 2024, the European Union agreed to ban large companies from "
    "destroying their unsold clothes and shoes. Some brands now offer repair services and take back old clothes, and "
    "second-hand clothing is one of the fastest-growing parts of the market, especially among young shoppers.",
    "So, what's my conclusion? Recycling technology will help, but it won't solve the problem on its own. The most "
    "sustainable garment is the one that's already in your closet. All we need to do is buy less and keep our clothes "
    "longer. Simple to say, of course, and much harder to do.",
]
SUMMARY_MODEL = (
    "The lecture was about fast fashion: cheap, trendy clothes that are designed and sold very quickly. Production "
    "roughly doubled between 2000 and 2014, while people kept each item for half as long. The professor described the "
    "environmental costs: one cotton T-shirt can take about two thousand seven hundred liters of water, the industry "
    "produces between two and eight percent of global emissions, and synthetic clothes release microplastics. Less "
    "than one percent of clothing material is recycled into new clothes. There is also a human cost, shown by the "
    "Rana Plaza collapse in 2013. People keep buying because clothes are cheap. He concluded that the best solution "
    "is to buy less and keep clothes longer."
)
REPEAT = [
    "Fashion moves fast.",
    "What has changed is the speed.",
    "Cotton is a very thirsty crop.",
    "Most old clothes end up in landfills.",
    "It was the collapse of Rana Plaza that forced the world to pay attention.",
    "The reason we keep buying is that the clothes are so cheap.",
    "The most sustainable garment is the one that's already in your closet.",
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
