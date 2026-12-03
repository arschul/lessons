"""Fast Fashion — what is the true cost of a cheap T-shirt? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Fast_Fashion_Student_Pack.pdf
  advanced/Fast_Fashion_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/fast_fashion.py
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
NOTES_EX = ("Definition", "fast fashion = cheap, <b>trendy</b> clothing")
NOTES = [
    ("Production", "people now keep each item about @1 as long"),
    ("Cost 1: water", "one cotton T-shirt: around @2 liters"),
    ("Cost 2: emissions and plastic", "fashion = 2 to @3 % of global greenhouse gas emissions<br>"
     "over half of our clothes: synthetic fibers like @4"),
    ("Cost 3: waste", "most of it is buried in @5 or burned"),
    ("Human cost", "many garments made in countries where @6 are low<br>"
     "Rana Plaza, April 2013: a building with @7 stories; more than @8 workers killed"),
    ("What can be done", "some brands offer @9 services and take back old clothes<br>"
     "@10 clothing: one of the fastest-growing parts of the market"),
]
LISTEN_KEY = [
    ("half", "people kept each item for about half as long"),
    ("2,700 / two thousand seven hundred", "around two thousand seven hundred liters of water"),
    ("8 / eight", "between two and eight percent of global greenhouse gas emissions"),
    ("polyester", "synthetic fibers like polyester"),
    ("landfills", "most of it is buried in landfills or burned"),
    ("wages", "countries like Bangladesh, Vietnam and Cambodia, where wages are low"),
    ("eight / 8", "an eight-story building called Rana Plaza"),
    ("1,100 / eleven hundred", "more than eleven hundred workers were killed"),
    ("repair", "some brands now offer repair services and take back old clothes"),
    ("second-hand", "second-hand clothing is one of the fastest-growing parts of the market"),
]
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

SPEAK_TITLE = "Brand crisis meeting"
SUMMARY_COVER = ("what fast fashion is, two environmental costs, the human cost, why people keep buying, and the "
                 "professor's conclusion.")
HOW_TITLE = "How the crisis meeting works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Managers:</b> read your card and plan a 1-minute proposal (2 min). <b>CEO:</b> plan your questions.",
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
    'Meeting set-up (2 min): groups of up to six. Read the five "How the crisis meeting works" steps and the example '
    "opening aloud. Hand out the role cards: five managers (PR, Production, Finance, Design, Marketing) and one CEO. "
    "With smaller groups, leave out Design first, then Marketing.",
    "Prep (2 min): managers read their card and prepare a 1-minute proposal. The CEO prepares questions.",
    "Meeting (7 min): each manager speaks (1 min), then open discussion. The CEO must choose one main response and "
    "justify it in 30 seconds.",
    "Feedback (1 min): each CEO announces the decision and the deciding reason.",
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
    "is / buy less / all / we need to do",
    "that / causes microplastics / it's / polyester",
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
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute environmental studies lecture, "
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

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why, opts=None):
    d = {"q": q, "a": a, "p": p, "quote": quote, "why": why}
    if opts:
        d["opts"] = opts
    return d


READ_TITLE = "The Second Life of Clothes"
READ_SUB = "Where donated clothing really goes"
READ = [
    ("A", "Dropping a bag of old clothes into a donation bin feels like an act of generosity. Many people assume that "
          "the clothes will be given to someone in need nearby. In reality, only a small share of donated clothing is "
          "sold in local charity shops. Charities in wealthy countries receive far more than they can sell, so most "
          "of what they collect is sold on to commercial traders, who sort it, press it into large bales and export "
          "it around the world. The money from these sales helps charities pay for their work, so the system is "
          "important to them." " Donors, however, rarely see what happens after the bin is emptied."),
    ("B", "The global trade in used clothing is enormous. Wealthy countries export several million tons of "
          "secondhand clothes each year, much of it to countries in Africa, South Asia and Eastern Europe. "
          "Supporters of the trade point out that it creates jobs for importers, market traders, tailors and "
          "cleaners, and that it allows people with low incomes to buy good-quality clothing cheaply. For many "
          "buyers, a secondhand shirt from abroad is better made than a new one at a similar price. In some "
          "countries, used clothing is sold in almost every town market." " Local tailors often alter the clothes to suit local styles and sizes, adding value before they are "
          "sold again."),
    ("C", "One of the largest secondhand markets in the world is Kantamanto, in Accra, the capital of Ghana. Around "
          "30,000 people work there, and researchers estimate that about fifteen million items arrive every week. "
          "Traders buy sealed bales without knowing exactly what is inside. As fast fashion has grown, the quality of "
          "the bales has fallen: more clothes are made from cheap synthetic fabric, are damaged, or are simply "
          "unwanted. Traders estimate that a large share of each bale cannot be sold, and many borrow money to buy "
          "bales they cannot be sure will make a profit."),
    ("D", "The clothing that cannot be sold often ends up in informal dumps, on beaches or in the sea. Environmental "
          "groups in Ghana have documented tangled masses of fabric washing up on the coast near Accra. Because the "
          "city's waste services cannot cope with the volume, some clothing is burned in the open, releasing smoke "
          "into nearby neighborhoods. Critics argue that wealthy countries are, in effect, exporting their waste "
          "problem to places less able to manage it, while continuing to describe the trade as recycling." " Some groups have called on clothing brands to pay the cost of dealing with this waste."),
    ("E", "Some governments have tried to limit imports. In 2016, the countries of the East African Community "
          "proposed phasing out imports of used clothing in order to protect local textile industries. The plan met "
          "strong opposition from the United States, which threatened to remove trade benefits, and most of the "
          "countries abandoned it. Rwanda went ahead with high import taxes, and as a result lost some of its trade "
          "privileges with the United States." " Other member countries feared similar penalties. The case showed how difficult it is for a single country to change a "
          "global trade."),
    ("F", "Meanwhile, resale has become fashionable in wealthy countries themselves. Online platforms that allow "
          "people to sell their own clothing have grown rapidly, and some large brands now run their own secondhand "
          "programs. Researchers welcome this trend but warn that it will only help if people buy fewer new clothes. "
          "If resale simply makes it easier to get rid of clothes and buy more, the total amount of clothing "
          "produced, and eventually thrown away, may continue to rise." " Buying less, rather than buying secondhand, remains the most effective choice."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("Most donated clothing is sold in local charity shops.", "FALSE"),
     "items": [
         I("Charities in wealthy countries sell most of the clothes they collect to commercial traders.", "TRUE", "A",
           "most of what they collect is sold on to commercial traders", "A direct paraphrase."),
         I("Kantamanto market was founded in the 1960s.", "NOT GIVEN", "C",
           "One of the largest secondhand markets in the world is Kantamanto",
           "The passage describes the market today; nothing about its history."),
         I("Traders at Kantamanto can inspect the contents of a bale before buying it.", "FALSE", "C",
           "Traders buy sealed bales without knowing exactly what is inside",
           "Sealed bales cannot be inspected; the passage says the opposite."),
         I("The quality of bales arriving in Ghana has fallen as fast fashion has grown.", "TRUE", "C",
           "As fast fashion has grown, the quality of the bales has fallen", "Almost word for word."),
         I("The United States supported the East African Community's plan.", "FALSE", "E",
           "The plan met strong opposition from the United States", "Opposition, not support."),
     ]},
    {"type": "matchinfo",
     "ex": ("the belief that donated clothes stay in the local area", "A"),
     "items": [
         I("a claim that wealthy countries send their waste problems abroad", "D", "D",
           "exporting their waste problem to places less able to manage it",
           "A and B describe exports of clothing, but only D calls it exporting waste."),
         I("an example of a country that was penalized for limiting imports", "E", "E",
           "as a result lost some of its trade privileges",
           "Ghana (C, D) receives clothes but is not penalized."),
         I("benefits of the used-clothing trade for buyers with little money", "B", "B",
           "allows people with low incomes to buy good-quality clothing cheaply",
           "F is about resale in wealthy countries, not low-income buyers."),
         I("a condition under which resale would help reduce waste", "F", "F",
           "it will only help if people buy fewer new clothes", "No other paragraph discusses resale platforms."),
     ]},
    {"type": "mc",
     "ex": ("What happens to most clothing that charities cannot sell?",
            ["It is burned.", "It is sold to commercial traders.", "It is returned to donors.",
             "It is given away locally."], "B"),
     "items": [
         I("About how many people work at Kantamanto?", "C", "C", "Around 30,000 people work there",
           "Fifteen million (D) is the number of items per week; A and B are not mentioned.",
           ["3,000", "15,000", "30,000", "15 million"]),
         I("According to paragraph D, why is some clothing burned in the open?", "A", "D",
           "Because the city's waste services cannot cope with the volume",
           "B, C and D are not given as reasons.",
           ["The city's waste services cannot handle the amount.", "It produces cheap energy.",
            "It is too damaged to export again.", "Traders need space in the market."]),
         I("Why did the East African Community want to phase out used-clothing imports?", "D", "E",
           "in order to protect local textile industries",
           "A, B and C are not mentioned; the US, not the EAC, threatened penalties.",
           ["To reduce pollution on beaches", "To punish the United States", "To raise money from taxes",
            "To protect local textile industries"]),
         I("What do researchers say about resale platforms?", "B", "F",
           "it will only help if people buy fewer new clothes",
           "A goes too far. C and D contradict the passage: brands run programs, and resale has grown.",
           ["They will solve the waste problem on their own.", "They help only if people buy fewer new clothes.",
            "They are run mainly by charities.", "They have stopped growing."]),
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
COVER = {'about': 'Clothes have never been cheaper or easier to buy. Fast fashion brands can copy a catwalk trend and sell it in stores within weeks, and many people now wear an item only a few times before throwing it away. Behind the low prices are polluted rivers, mountains of waste and workers paid very little. In this lesson you will explore how the fast fashion system works, who pays the real cost of a cheap T-shirt, and what brands, governments and shoppers could do differently.', 'facts': [('A truck every second', 'The equivalent of one garbage truck of textiles is burned or sent to a landfill every second around the world.', 'Ellen MacArthur Foundation, A New Textiles Economy, 2017.'),
    ('From sketch to store', 'Zara has become famous for moving new designs from its designers to its stores in just a few weeks.', 'Business school case studies of Inditex and Zara.'),
    ('Thousands a day', 'Ultra-fast brands such as Shein have been reported to add thousands of new items to their websites every day.', 'Industry and news analyses of Shein, 2022–2023.'),
    ('Plastic in the wash', 'Washing synthetic clothes can release hundreds of thousands of tiny plastic fibers in a single load.', 'Napper and Thompson, Marine Pollution Bulletin, 2016.')], 'words': [('bale', 'n.', '/beɪl/', 'a large, tightly tied bundle of material', 'The truck was loaded with bales of old clothes.'),
    ('resale', 'n.', '/ˈriː.seɪl/', 'selling something again after buying it', 'There is a big resale market for sneakers.'),
    ('secondhand', 'adj.', '/ˌsek.əndˈhænd/', 'owned by someone else before', 'She bought a secondhand jacket at the market.'),
    ('polyester', 'n.', '/ˌpɑː.liˈes.tɚ/', 'a synthetic fabric made from oil', 'Most sports shirts are made of polyester.'),
    ('tailor', 'n.', '/ˈteɪ.lɚ/', 'a person who makes or repairs clothes', 'The tailor shortened my pants.'),
    ('importer', 'n.', '/ɪmˈpɔːr.t̬ɚ/', 'a business that brings goods into a country to sell', 'The importer buys coffee machines from Italy.'),
    ('dump', 'n.', '/dʌmp/', 'a place where trash is left', 'Old furniture ended up at the dump.'),
    ('trendy', 'adj.', '/ˈtren.di/', 'fashionable at the moment', 'They opened a trendy café downtown.')], 'think': ['How many items of clothing did you buy last year? How many do you really wear?', 'Would you pay twice as much for clothes that were made ethically? Why or why not?']}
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
