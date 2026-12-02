"""Cultivated Meat — will meat grown from cells replace meat from farms? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Cultivated_Meat_Student_Pack.pdf
  advanced/Cultivated_Meat_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/cultivated_meat.py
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

SLUG = "Cultivated_Meat"
TOPIC = FOOT_TOPIC = "Cultivated Meat"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — will meat grown from cells replace meat from farms?"

INTERVIEW = [
    "How often do you eat meat? Has that changed in recent years? Why?",
    "Would you try meat grown from animal cells in a lab? Why or why not?",
    "Some people say we should eat less meat to protect the environment. Do you agree? Why?",
    "Describe a new food you tried that surprised you. What was it like?",
    "What do you think people will eat in fifty years? Explain.",
]
SHORT_QS = "1, 2 and 5"

VOCAB = [
    ("cultivate", "c"), ("livestock", "h"), ("emissions", "a"), ("scale up", "f"), ("viable", "j"),
    ("skeptic", "e"), ("approve", "b"), ("alternative", "i"), ("affordable", "d"), ("consumer", "g"),
]
DEFS = {
    "a": "gases sent into the air, especially ones that cause global warming",
    "b": "to officially allow something",
    "c": "to grow something under controlled conditions",
    "d": "cheap enough for most people to buy",
    "e": "a person who doubts that something is true or useful",
    "f": "to increase the size or amount of production",
    "g": "a person who buys goods or services",
    "h": "animals such as cows, pigs and chickens kept on a farm",
    "i": "something that can be used instead of something else",
    "j": "able to work successfully, especially as a business",
}
EX0 = ("bioreactor", "a large container in which cells or microorganisms are grown")
BOX = ["cultivate", "livestock", "emissions", "scale up", "viable", "skeptic", "approve", "alternative",
       "affordable", "consumer"]
STRUCK = "skeptic"
EX2B = "Example: My uncle is a <b>skeptic</b>: he says he'll never eat meat from a factory."
PARA = (
    "Raising {1} uses huge areas of land and produces large amounts of greenhouse gas {2}. Some scientists believe the "
    "answer is to {3} meat from animal cells in large steel tanks. Supporters see it as an {4} to traditional meat "
    "that could feed a growing population without harming animals. In 2020, Singapore became the first country to "
    "{5} its sale. However, companies still face major problems. They need to {6} production from small labs to huge "
    "factories, and they must make their products {7} for ordinary families. Investors want to know whether the "
    "business is {8}, and every company knows that, in the end, the {9} will decide."
)
PARA_KEY = ["livestock", "emissions", "cultivate", "alternative", "approve", "scale up", "affordable", "viable",
            "consumer"]
KEY2B_WHY = ("4 vs 7: <i>an ___ to traditional meat</i> needs a noun + <i>to</i> (alternative); <i>make their products "
             "___</i> needs an adjective (affordable). 6: <i>scale up</i> production <i>from… to…</i>.")
PRON = ("<i>cultivate</i> /ˈkʌltəˌveɪt/, <i>viable</i> /ˈvaɪəbəl/, <i>livestock</i> /ˈlaɪvˌstɑk/, "
        "<i>skeptic</i> /ˈskɛptɪk/")
CLUE = ("Point out the clues that decide each gap: <i>Raising ___ uses huge areas of land</i> needs a noun for farm "
        "animals (livestock); <i>whether the business is ___</i> needs an adjective meaning able to succeed (viable).")

PRE_Q = "Before you listen. What might be good and bad about meat grown from cells in a lab? Write two ideas."
NOTES_EX = ("Definition", "cultivated meat, sometimes called <b>lab-grown</b> meat")
NOTES = [
    ("The 2013 burger", "cost: over $@1"),
    ("Why grow meat in a lab?", "animal farming provides less than a @2 of our calories"),
    ("How it is made", "cells taken by a procedure similar to a @3<br>cells placed in a @4 (a large steel tank)<br>"
     "products: chicken @5 or burgers"),
    ("Approvals", "2023: the US approved cultivated @6"),
    ("Challenge 1: cost and scale", "factories would need to be perhaps @7 of times bigger"),
    ("Challenge 2: energy", "tanks kept sterile and at @8 temperature"),
    ("Challenge 3: people", "traditional @9 worry about their jobs"),
    ("For next week", "read two @10, one for and one against"),
]
LISTEN_KEY = [
    ("300,000 / three hundred thousand", "it cost over three hundred thousand dollars"),
    ("fifth", "it provides less than a fifth of our calories"),
    ("biopsy", "a harmless procedure similar to a biopsy"),
    ("bioreactor", "the cells are placed in a bioreactor, a large steel tank"),
    ("nuggets", "shaped into products like chicken nuggets or burgers"),
    ("chicken", "the United States approved cultivated chicken from two companies"),
    ("thousands", "perhaps thousands of times bigger"),
    ("body", "kept sterile and at body temperature"),
    ("farmers", "traditional farmers worry about their jobs"),
    ("articles", "please read two articles, one for and one against"),
]
QS = [
    ("What is the lecture mainly about?",
     ["How to cook healthy burgers",
      "The history of vegetarianism",
      "Why farmers oppose new technology",
      "What cultivated meat is, why it was developed, and the challenges it faces"]),
    ("What happened in London in 2013?",
     ["Two critics tasted the first burger grown from cells.",
      "Singapore approved cultivated meat.",
      "Mark Post opened a restaurant.",
      "Cultivated meat went on sale in supermarkets."]),
    ("According to the FAO, about what share of human-caused greenhouse gas emissions comes from livestock?",
     ["Around 4 percent", "Around 14 percent", "Around 40 percent", "Less than 1 percent"]),
    ("What happens to the cells in a bioreactor?",
     ["They are frozen for later use.",
      "They are cooked at high temperatures.",
      "They are fed nutrients and multiply.",
      "They are mixed with animal blood."]),
    ("Which country was the first to approve the sale of cultivated meat?",
     ["The United States", "Israel", "The Netherlands", "Singapore"]),
    ("What can be inferred about the price of cultivated meat?",
     ["It will soon be lower than the price of traditional meat.",
      "It has fallen a lot but is still too high to compete.",
      "It has stayed the same since 2013.",
      "It is controlled by governments."]),
    ("What is the professor's view of the study on cultivated beef's emissions?",
     ["It proves that cultivated meat is bad for the environment.",
      "It is the most reliable study available.",
      "It is an early result, and the question is still open.",
      "It should be ignored completely."]),
    ("Why does the professor mention Florida and Alabama?",
     ["To show that some governments are resisting cultivated meat",
      "To give examples of large cattle farms",
      "To describe where bioreactors are built",
      "To explain why prices are falling"]),
    ("Why will most early products probably be hybrids?",
     ["Hybrids taste exactly like beef.",
      "The law requires it.",
      "Mixing in plant-based ingredients keeps costs down.",
      "Consumers prefer plants."]),
    ("What does the professor predict?",
     ["Cultivated meat will replace traditional meat within ten years.",
      "It probably won't replace traditional meat in the next ten years, but it may become common later.",
      "It will never be sold again.",
      "It will be banned everywhere."]),
]
KEY_3D = ["d", "a", "b", "c", "d", "b", "c", "a", "c", "b"]
WHY_3D = [
    ("Main idea", "a, b and c are not the topic; farmers are only one small part."),
    ("Detail", "Two food critics tasted Mark Post's burger, made from cells, in a TV studio."),
    ("Detail", "Around 14% (FAO); a and c misstate the figure."),
    ("Detail", "The cells are fed sugars, amino acids, vitamins and growth factors, and they multiply."),
    ("Detail", "Singapore, in December 2020; the US (2023) and Israel (2024) came later."),
    ("Inference", "Prices fell dramatically, but factories would need to be thousands of times bigger to compete."),
    ("Attitude", '"The honest answer is that we don\'t know." The study hasn\'t been fully reviewed.'),
    ("Purpose", "Both states banned its sale in 2024."),
    ("Detail", '"That keeps costs down."'),
    ("Detail", '"Unlikely to replace… in the next ten years," but it "may well become an everyday product."'),
]
MAIN_IDEA = ("Cultivated meat could reduce the environmental cost of farming animals, but high costs, uncertain energy "
             "use and skeptical consumers mean it is unlikely to replace traditional meat soon.")

SPEAK_TITLE = "Press conference"
SUMMARY_COVER = ("what cultivated meat is, how it is made, where it has been approved, two challenges, and the "
                 "professor's prediction.")
HOW_TITLE = "How the press conference works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Company:</b> plan a 1-minute opening statement. <b>Journalists:</b> plan three questions. <b>Moderator:</b> "
    "plan the order (2 min).",
    "The CEO gives a 1-minute opening statement. Then the journalists ask questions, and the company answers.",
    "Say how certain you are about the future (<i>bound to, likely to, may well, unlikely to</i>).",
    "The Moderator announces whether the company convinced the room and explains why in 30 seconds.",
]
EX_PITCH = ("Example question: Is your price really <b>likely to fall</b>, or is it <b>bound to stay</b> higher than "
            "farm chicken for years?")
SITUATION = ("A cultivated-meat start-up is about to launch its first product, chicken nuggets, in your country's "
             "supermarkets. Two company representatives answer questions from three journalists.")
CARD_LABELS = ("Your angle", "Expect pushback")
CARDS = [
    ("Company", "Founder and CEO",
     "your chicken is real meat, no animal is killed, and your price has fallen 90% in five years.",
     "you still lose money on every pack, and it costs twice as much as farm chicken."),
    ("Company", "Chief scientist",
     "the cells grow in clean, sterile tanks without antibiotics, so the product is very safe.",
     "what exactly is in the growth liquid, and is the food really natural?"),
    ("Journalist", "Environment reporter",
     "ask whether the factory really cuts emissions, since it uses a lot of electricity.",
     "the company will say that the early studies haven't been fully reviewed yet."),
    ("Journalist", "Farming reporter",
     "ask what will happen to cattle and chicken farmers if the product succeeds.",
     "the company will say that farmers could supply cells or plant ingredients."),
    ("Journalist", "Consumer reporter",
     "ask whether ordinary families will ever be able to afford it, and how it tastes.",
     "the company will say that prices are bound to fall as factories grow."),
]
CHAIR = ("Chair", "Press Conference Moderator",
         "open the conference, give everyone turns, keep answers under 1 minute and make sure every journalist asks "
         "at least two questions.",
         "At the end, announce whether the company convinced the room (yes, no or partly) and explain why in 30 "
         "seconds.")
USEFUL = ("Prices are bound to… / We're likely to… / It's unlikely that… / Could you be more specific? / With respect, "
          "that doesn't answer my question.")
STAGE4 = [
    "Press conference set-up (2 min): groups of up to six. Read the five steps and the example question aloud. Hand "
    "out the role cards: two company representatives (CEO, Chief scientist), three journalists (Environment, Farming, "
    "Consumer) and one Moderator. With smaller groups, leave out the Farming reporter first, then the Chief scientist.",
    "Prep (2 min): the company plans an opening statement; journalists plan three questions each; the Moderator plans "
    "the order.",
    "Press conference (7 min): the CEO opens (1 min), then the journalists ask questions and the company answers. The "
    "Moderator must decide whether the company convinced the room and explain why in 30 seconds.",
    "Feedback (1 min): each Moderator announces the verdict and the deciding moment.",
]

GRAM_TITLE = "Future forms and certainty"
GRAM_SHORT = "Future and certainty"
DISC_PROMPT = "Discovery. Underline the words that talk about the future. How certain is the speaker?"
DISC_EX = "Example: Costs <b>are likely to</b> fall. (probable)"
DISCOVERY = [
    "The world's demand for meat is expected to keep rising as incomes grow.",
    "Regulators in several other countries are set to review applications in the coming years.",
    "Prices are bound to fall further as production grows, but no one knows how far.",
    "Most early products will probably be hybrids, mixing animal cells with plant-based ingredients.",
    "Cultivated meat is unlikely to replace traditional meat in the next ten years.",
    "It may well become an everyday product within your lifetimes.",
]
GT_HEAD = ["How certain?", "Language"]
GT_ROWS = [
    ["Almost certain", "<b>will</b>, <b>is bound to</b>, <b>is certain to</b>"],
    ["Probable", "<b>will probably</b>, <b>is likely to</b>, <b>is expected to</b>"],
    ["Planned or scheduled", "<b>is set to</b>, <b>is due to</b>, <b>is going to</b>"],
    ["Possible", "<b>may / might / could</b>; fairly likely: <b>may well</b>"],
    ["Improbable", "<b>is unlikely to</b>, <b>probably won't</b>"],
]
PARTB_PROMPT = "Rewrite each prediction with the word or words in brackets. Keep the meaning the same."
PARTB_EX = "Example: It's very likely that prices will fall. <i>(likely)</i> → <b>Prices are likely to fall.</b>"
PARTB = [
    "I'm sure the first products will be expensive. <i>(bound)</i>",
    "It's not likely that farmers will support the idea. <i>(unlikely)</i>",
    "The factory is scheduled to open in 2027. <i>(set)</i>",
    "Experts predict that demand will grow. <i>(expected)</i>",
    "It's possible that supermarkets will sell it within ten years. <i>(could)</i>",
    "There's a good chance that it will become cheaper. <i>(probably)</i>",
]
BUILD_EX = "Example: likely / are / to fall / costs → <b>Costs are likely to fall.</b>"
BUILD = [
    "are / prices / bound to / fall",
    "is / to open / set / the new factory",
    "unlikely / it / to replace / is / beef",
    "probably / will / be / hybrids / most products",
    "expected / demand / to rise / is",
]
KEY_5A = [
    "<i>is expected to</i> (probable)",
    "<i>are set to</i> (planned)",
    "<i>are bound to</i> (almost certain)",
    "<i>will probably</i> (probable)",
    "<i>is unlikely to</i> (improbable)",
    "<i>may well</i> (possible, fairly likely)",
]
KEY_5B = [
    "The first products are bound to be expensive.",
    "Farmers are unlikely to support the idea.",
    "The factory is set to open in 2027.",
    "Demand is expected to grow.",
    "Supermarkets could sell it within ten years.",
    "It will probably become cheaper.",
]
KEY_5C = [
    "Prices are bound to fall.",
    "The new factory is set to open.",
    "It is unlikely to replace beef.",
    "Most products will probably be hybrids.",
    "Demand is expected to rise.",
]
STAGE5 = [
    "Discovery (5 min): students underline the future language in the six lecture extracts in Part A and decide how "
    "certain the speaker is.",
    "Concept check (3 min): draw a line from 0% to 100% on the board and place the phrases on it: <i>is unlikely "
    "to</i> → <i>may well</i> → <i>is likely to / will probably</i> → <i>is bound to</i>. Point out that <i>is set "
    "to</i> describes a plan, and that <i>probably</i> goes after <i>will</i> but before <i>won't</i> (<i>will "
    "probably</i>, <i>probably won't</i>).",
    "Controlled practice (7 min): pairs rewrite the six predictions in Part B with the words in brackets.",
]

PROF = ("Professor Silva",
        "Some governments are spending public money on research into cultivated meat, hoping it will reduce the "
        "environmental impact of farming. Others, including several US states, have banned its sale to protect "
        "traditional farmers and consumers. Should governments support cultivated meat or restrict it? Why?")
POST1 = ("Mei",
         "Governments should support it. Farming animals produces huge emissions, and the world's demand for meat is "
         "expected to keep rising. If public money helps the technology become affordable sooner, everyone benefits.")
POST2 = ("Andrés",
         "I think governments should be careful. We don't know the long-term health effects yet, and millions of "
         "farmers depend on traditional meat. Public money should go to farmers who reduce their emissions instead.")
MODEL_POST = (
    "Mei and Andrés both make reasonable points, but I don't think governments need to choose between farmers and new "
    "technology. Cultivated meat is unlikely to replace traditional meat soon, so farmers are bound to remain "
    "essential for decades. However, banning it completely would mean that consumers never get to decide for "
    "themselves. A better approach would be to fund independent research into its safety and energy use, so that the "
    "debate is based on evidence rather than fear. Admittedly, this research will probably take years. Even so, if "
    "the results are positive, cultivated meat may well become a viable alternative, and farmers could even help to "
    "supply the cells and plant ingredients that companies need."
)
MODEL_WHY = ("Why it scores well: a new idea (fund independent research instead of choosing sides) instead of simply "
             "choosing Mei or Andrés; five future structures (<i>is unlikely to, are bound to, will probably, may "
             "well, could</i>); a concession (<i>Admittedly… Even so</i>); lesson terms (<i>viable, alternative, "
             "consumers</i>).")

EMAIL = ("A new restaurant in your city has announced that it will be the first in the country to serve cultivated "
         "chicken. Write an email to the restaurant's manager, Ms. Tanaka. In your email:",
         ["say whether you would like to try it, and why",
          "ask one question about how the meat is made or tested",
          "suggest one way the restaurant could help customers feel confident about trying it"],
         "Ms. Tanaka, Restaurant Manager")

TOPIC_ROW = "Cultivated meat: will meat grown from cells replace meat from farms?"
GRAMMAR_ROW = ("Future forms and degrees of certainty: <i>is bound to, is set to, is expected to, will probably, is "
               "likely to, may well, is unlikely to</i>")
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute food science lecture, summarize "
        "it in 60 seconds, use 10 topic words with correct collocations, make predictions with the right degree of "
        "certainty, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the weak form of <i>to</i> /tə/ in <i>bound to</i>, <i>set to</i> and <i>likely to</i>"
HW_SETUP = ("Elicit polite question forms (<i>I was wondering how…, Could you tell me whether…</i>) and one thing "
            "that would make a customer feel safe trying a new food.")

LECTURE_TITLE = "Meat Without the Farm"
SPEAKER = "Professor (female), introductory food science class."
LECTURE_START = "Good morning, everyone."
SECOND_HALF = ("the challenges and the professor's prediction", "So, will we all be eating it soon?")
LECTURE = [
    "Good morning, everyone. In August 2013, in a television studio in London, two food critics tasted a hamburger. "
    "It was a little dry, they said, but it tasted like meat. And it was meat, real beef, but no cow had been killed "
    "to make it. The burger had been grown from cells in a laboratory by a team led by the Dutch scientist Mark Post, "
    "and it cost over three hundred thousand dollars. Today's topic is cultivated meat, sometimes called lab-grown "
    "meat.",
    "Why would anyone want to grow meat in a lab? Because traditional meat has a large environmental footprint. "
    "According to the UN's Food and Agriculture Organization, livestock produce around fourteen percent of "
    "human-caused greenhouse gas emissions. Animal farming uses most of the world's agricultural land, yet it "
    "provides less than a fifth of our calories. The world's demand for meat is expected to keep rising as incomes "
    "grow.",
    "So how is it made? First, scientists take a small sample of cells from a living animal, through a harmless "
    "procedure similar to a biopsy. Then the cells are placed in a bioreactor, a large steel tank, where they're fed "
    "a liquid full of nutrients: sugars, amino acids, vitamins and growth factors. The cells multiply, and after a "
    "few weeks they can be harvested and shaped into products like chicken nuggets or burgers.",
    "For years, this was only science. But in December 2020, Singapore became the first country to approve the sale "
    "of cultivated meat: chicken bites made by an American company. In 2023, the United States approved cultivated "
    "chicken from two companies, and in 2024, Israel approved cultivated beef. Regulators in several other countries "
    "are set to review applications in the coming years.",
    "So, will we all be eating it soon? Probably not. The first challenge is cost and scale. Prices have fallen "
    "dramatically since 2013. Prices are bound to fall further as production grows, but no one knows how far. "
    "Today's bioreactors are small, and companies would need enormous factories, perhaps thousands of times bigger, "
    "to compete with traditional farms.",
    "The second challenge is energy. Bioreactors must be kept sterile and at body temperature, which uses a lot of "
    "electricity. One early study, which hasn't yet been fully reviewed by other scientists, suggested that if the "
    "growth liquid is made to pharmaceutical standards, cultivated beef could actually produce more emissions than "
    "conventional beef. Other researchers say that with clean energy and cheaper ingredients, the footprint could be "
    "much smaller. Right now, the honest answer is that we don't know.",
    "The third challenge is people. Many consumers are skeptical about food made in a factory, and traditional "
    "farmers worry about their jobs. In 2024, the states of Florida and Alabama banned the sale of cultivated meat. "
    "Most early products will probably be hybrids, mixing animal cells with plant-based ingredients. That keeps "
    "costs down.",
    "So what's my prediction? Cultivated meat is unlikely to replace traditional meat in the next ten years. The "
    "costs are still too high, and the environmental benefits aren't yet proven. But the technology is improving "
    "quickly. It may well become an everyday product within your lifetimes. For next week, please read two articles, "
    "one for and one against, and decide which arguments you find most convincing.",
]
SUMMARY_MODEL = (
    "The lecture was about cultivated meat, which is real meat grown from animal cells without killing animals. The "
    "first cultivated burger was tasted in London in 2013 and cost over three hundred thousand dollars. Supporters "
    "want it because livestock produce around fourteen percent of human-caused emissions and use most farmland. To "
    "make it, cells are taken from an animal and fed nutrients in a bioreactor. Singapore approved it first, in 2020, "
    "followed by the United States and Israel. The professor described three challenges: cost and scale, energy use, "
    "and skeptical consumers, including bans in two US states. She concluded that it is unlikely to replace "
    "traditional meat in the next ten years, but it may well become common later."
)
REPEAT = [
    "No animal was killed.",
    "The burger tasted like meat.",
    "The cells are fed in a steel tank.",
    "Prices are bound to fall further.",
    "Singapore was the first country to approve it.",
    "Most early products will probably mix animal cells with plants.",
    "It's unlikely to replace traditional meat in the next ten years, but it may well become common later.",
]

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why, opts=None):
    d = {"q": q, "a": a, "p": p, "quote": quote, "why": why}
    if opts:
        d["opts"] = opts
    return d


READ_TITLE = "Growing Pains"
READ_SUB = "The long road from laboratory to dinner plate"
READ = [
    ("A", "The idea of growing meat without animals is older than many people realize. In a 1931 essay, Winston "
          "Churchill predicted that within fifty years people would no longer need to raise a whole chicken just to "
          "eat its breast or wing; instead, the parts would be grown separately. His timing was wrong, but the idea "
          "survived. For most of the twentieth century, however, growing animal cells outside the body was mainly a "
          "tool for medical research, not food. Only in the early 2000s did scientists begin to treat it seriously "
          "as a way of producing meat." " Early experiments produced only tiny pieces of tissue, far from anything that looked like a meal."),
    ("B", "One of the biggest technical problems involves what the cells are fed. To multiply, cells need a liquid "
          "called a growth medium, containing sugars, amino acids, vitamins and signals that tell them to divide. For "
          "decades, laboratories used fetal bovine serum, taken from the blood of unborn calves at slaughterhouses. "
          "It worked well but was expensive, varied from batch to batch and depended on the very livestock industry "
          "that cultivated meat was meant to replace. For many people, it also undermined the claim that no animals "
          "were harmed." " Companies also had to stop cells from being contaminated by bacteria, which multiply much faster "
          "than animal cells."),
    ("C", "Developing a growth medium without animal ingredients has therefore been a priority for the industry. "
          "Several companies now report that they have done so, and in 2023 Singapore's regulators allowed the use "
          "of serum-free medium in commercial production. Nevertheless, the ingredients remain costly because they "
          "are produced in small quantities, often to the high standard required for medicines rather than food. "
          "Experts disagree about how quickly these costs can fall, and their estimates vary widely." " Some predict that cultivated meat could match the price of conventional meat within a decade; others "
          "believe that may never happen."),
    ("D", "Another debate concerns the name. Early supporters called the product clean meat, a term that critics "
          "said unfairly implied that conventional meat was dirty. Newspapers often prefer lab-grown meat, which "
          "companies dislike because it sounds artificial. Surveys suggest that names matter: in one study, people "
          "were more willing to try the product when it was described in neutral terms. Most companies and "
          "regulators have now settled on cultivated meat, although some farming groups argue that the word meat "
          "should be reserved for animals." " In some countries, the debate has moved from newspapers to courts and parliaments."),
    ("E", "Taste tests and surveys show that consumers are curious but cautious. Many say they would try cultivated "
          "meat once, but fewer say they would buy it regularly, and willingness tends to be higher among younger "
          "people and those who already eat less meat. Price is a major concern, but so is a vague feeling that the "
          "product is unnatural. Some researchers argue that public acceptance, rather than technology, may become "
          "the biggest obstacle, since even a cheap product will fail if people refuse to eat it." " Clear labeling and the chance to taste the product appear to increase willingness."),
    ("F", "The first sale took place in December 2020, when a restaurant in Singapore served chicken nuggets made "
          "partly from cultivated cells. Since then, a handful of products have appeared in restaurants in Singapore "
          "and the United States, usually for short periods and in small quantities. Supporters see these as the "
          "first steps of a food revolution; skeptics point out that nearly a century after Churchill's prediction, "
          "cultivated meat is still far from the average supermarket." " Whether it ever arrives there may depend as much on politics and public opinion as on science."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("Churchill predicted that parts of a chicken could one day be grown separately.", "TRUE"),
     "items": [
         I("Churchill's prediction came true within fifty years.", "FALSE", "A", "His timing was wrong",
           "The passage says his timing was wrong; nearly a century later the product is still rare."),
         I("Medical researchers grew animal cells outside the body during the twentieth century.", "TRUE", "A",
           "growing animal cells outside the body was mainly a tool for medical research", "A direct paraphrase."),
         I("The ingredients for serum-free growth media are now produced in large quantities.", "FALSE", "C",
           "they are produced in small quantities", "Small quantities, not large."),
         I("The term clean meat was invented by a newspaper journalist.", "NOT GIVEN", "D",
           "Early supporters called the product clean meat",
           "Supporters used the term, but we are not told who invented it. Newspapers prefer a different term."),
         I("Older people are generally more willing to try cultivated meat than younger people.", "FALSE", "E",
           "willingness tends to be higher among younger people", "The passage says the opposite."),
     ]},
    {"type": "mc",
     "ex": ("What is a growth medium?",
            ["A type of animal cell", "A liquid that feeds the cells", "A machine for growing cells",
             "A plant-based meat substitute"], "B"),
     "items": [
         I("Which of these is NOT mentioned as a problem with fetal bovine serum?", "D", "B",
           "It worked well but was expensive, varied from batch to batch and depended on the very livestock industry",
           "A, B and C are all listed in paragraph B. Safety is never mentioned.",
           ["It was expensive.", "It varied from batch to batch.", "It depended on the livestock industry.",
            "It was unsafe to eat."]),
         I("Why do serum-free ingredients remain expensive?", "B", "C",
           "they are produced in small quantities, often to the high standard required for medicines",
           "A, C and D are not mentioned. Singapore approved the medium; it does not supply it.",
           ["They must be imported from Singapore.", "They are made in small amounts to medical standards.",
            "They still contain some animal blood.", "Regulators charge high fees."]),
         I("Why do companies dislike the term lab-grown meat?", "A", "D", "which companies dislike because it sounds "
           "artificial", "C is the criticism of <i>clean meat</i>. B and D are not mentioned.",
           ["It sounds artificial.", "It is too long for packaging.", "It suggests that farm meat is dirty.",
            "It has been banned by regulators."]),
         I("According to some researchers, what may become the biggest obstacle?", "C", "E",
           "public acceptance, rather than technology, may become the biggest obstacle",
           "A: price is <i>a</i> concern, not the biggest. B: technology is contrasted with acceptance. D is not mentioned.",
           ["The price of the product", "The technology", "Whether the public accepts it", "Its taste"]),
     ]},
    {"type": "summary",
     "title": "From first sale to supermarket",
     "box": [("A", "December"), ("B", "nuggets"), ("C", "handful"), ("D", "revolution"), ("E", "supermarket"),
             ("F", "January"), ("G", "breasts"), ("H", "majority"), ("I", "crisis"), ("J", "farm")],
     "ex": "A",
     "text": "The first sale of cultivated meat took place in {0} 2020, when a restaurant in Singapore served chicken "
             "{1}. Since then, only a {2} of products have been sold, usually for short periods. Supporters believe "
             "these mark the start of a food {3}, but skeptics note that the product is still far from the average "
             "{4}.",
     "items": [
         I("", "B", "F", "served chicken nuggets", "<i>Breasts</i> (G) comes from Churchill's prediction in A."),
         I("", "C", "F", "a handful of products", "<i>Majority</i> (H) contradicts <i>only</i>."),
         I("", "D", "F", "the first steps of a food revolution", "<i>Crisis</i> (I) is negative; supporters are positive."),
         I("", "E", "F", "still far from the average supermarket",
           "<i>Farm</i> (J) makes no sense here: the product is meant to replace farms."),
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
COVER = {'about': 'Imagine a burger made from real animal cells, but grown in a factory instead of on a farm. Cultivated meat is produced by taking a few cells from an animal and feeding them until they multiply into muscle and fat. Supporters say it could reduce animal suffering and greenhouse gases; critics question its cost, its safety and whether people will ever want to eat it. In this lesson you will explore how cultivated meat is made and whether it could really change what we eat.', 'facts': [('A mammoth meatball', 'In 2023, an Australian company presented a meatball made with cells containing a gene from the extinct woolly mammoth. It was not for sale.', 'Vow announcement, March 2023.'),
    ('Banned in Italy', 'In 2023, Italy passed a law banning the production and sale of cultivated meat.', 'Italian parliament, November 2023.'),
    ('Land for little food', "Livestock use most of the world's farmland but provide less than a fifth of the calories people eat.", 'Our World in Data (Poore and Nemecek, 2018).'),
    ('Treats for dogs', 'In 2025, a British pet food made with cultivated chicken went on sale in London, one of the first cultivated meat products sold in Europe.', 'Meatly, February 2025.')], 'words': [('bioreactor', 'n.', '/ˌbaɪ.oʊ.riˈæk.tɚ/', 'a large tank for growing living cells', 'The cells grow inside a steel bioreactor.'),
    ('slaughterhouse', 'n.', '/ˈslɑː.t̬ɚ.haʊs/', 'a place where animals are killed for food', 'The cattle were taken to the slaughterhouse.'),
    ('biopsy', 'n.', '/ˈbaɪ.ɑːp.si/', 'removing a little tissue from a body to study it', "The doctor took a biopsy from the patient's skin."),
    ('bovine', 'adj.', '/ˈboʊ.vaɪn/', 'relating to cows', 'Milk contains bovine proteins.'),
    ('sterile', 'adj.', '/ˈster.əl/', 'completely clean and free from bacteria', 'Surgeons use sterile instruments.'),
    ('regulator', 'n.', '/ˈreɡ.jə.leɪ.t̬ɚ/', 'an official body that controls an industry', 'Food regulators must approve new products.'),
    ('labeling', 'n.', '/ˈleɪ.bəl.ɪŋ/', "the information printed on a product's package", 'Clear labeling helps shoppers choose.'),
    ('footprint', 'n.', '/ˈfʊt.prɪnt/', 'the harm something does to the environment', 'Flying increases your carbon footprint.')], 'think': ['Would you try a burger made from cultivated meat? Why or why not?', 'What would make you trust a new type of food?']}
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
              "from card C (end of the Answer Key) aloud; students call out the word.")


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
    COVER_KEYCARD,  # placed here in this lesson: no room after the steps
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
