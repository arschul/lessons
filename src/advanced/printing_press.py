"""The Printing Press — how did Gutenberg's machine change the way ideas spread? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Printing_Press_Student_Pack.pdf
  advanced/Printing_Press_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/printing_press.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lesson_kit import (header, sec, part, L, kcard, nlist, stage, build,
                        ws, ex, wordbox, tbl, note, kgrid, pair)

LEVEL, PILL = "Advanced", "B2+ / C1"

# ═════════════════════════════ LESSON CONTENT ═══════════════════════════════

SLUG = "Printing_Press"
TOPIC = FOOT_TOPIC = "The Printing Press"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — how did Gutenberg's machine change the way ideas spread in Europe?"

INTERVIEW = [
    "Do you prefer reading printed books or reading on a screen? Why?",
    "Which invention from the last hundred years has changed your life the most? Explain.",
    "Some people say the internet has changed the world as much as the printing press did. Do you agree? Why?",
    "Describe a book or article that changed the way you think about something.",
    "Should governments ever be allowed to ban books or websites? Why or why not?",
]
SHORT_QS = "1, 3 and 5"

VOCAB = [
    ("manuscript", "c"), ("literacy", "h"), ("circulate", "a"), ("widespread", "f"), ("standardize", "j"),
    ("revolutionize", "e"), ("mass-produce", "b"), ("censor", "i"), ("accessible", "d"), ("investor", "g"),
]
DEFS = {
    "a": "to pass from person to person or from place to place",
    "b": "to make large numbers of the same product by machine",
    "c": "a book or document written by hand",
    "d": "easy to get, use or understand",
    "e": "to change something completely, usually in a positive way",
    "f": "existing or happening in many places or among many people",
    "g": "a person who puts money into a business to make a profit",
    "h": "the ability to read and write",
    "i": "to remove or ban parts of books, news or films",
    "j": "to make things the same by following one fixed set of rules",
}
EX0 = ("scribe", "a person whose job was to copy documents by hand")
BOX = ["manuscript", "literacy", "circulate", "widespread", "standardize", "revolutionize", "mass-produce",
       "censor", "accessible", "investor"]
STRUCK = "manuscript"
EX2B = "Example: Before printing, every book was a <b>manuscript</b>, copied slowly by hand."
PARA = (
    "Gutenberg needed money to build his workshop, so he borrowed from an {1}. His machine would eventually {2} the "
    "way knowledge was shared. For the first time, it was possible to {3} books, printing hundreds of identical "
    "copies in the time a scribe needed for one. Books became cheaper and more {4} to ordinary people, and {5} rates "
    "slowly began to rise as more people learned to read. New ideas could {6} quickly from city to city, and within "
    "a few decades, printing was {7} across Europe. Printers also helped to {8} spelling, because they needed one "
    "fixed form for each word. Not everyone was happy: some rulers and church leaders tried to {9} books that "
    "criticized them."
)
PARA_KEY = ["investor", "revolutionize", "mass-produce", "accessible", "literacy", "circulate", "widespread",
            "standardize", "censor"]
KEY2B_WHY = ('2 vs 6: <i>revolutionize</i> takes an object ("___ the way knowledge was shared"); <i>circulate</i> '
             'describes ideas moving ("from city to city"). 4 vs 7: <i>accessible to</i> people; <i>widespread '
             "across</i> a region.")
PRON = ("<i>literacy</i> /ˈlɪtərəsi/, <i>manuscript</i> /ˈmænjəˌskrɪpt/, <i>revolutionize</i> /ˌrɛvəˈluʃəˌnaɪz/, "
        "<i>circulate</i> /ˈsərkjəˌleɪt/")
CLUE = ("Point out the clues that decide each gap: <i>borrowed from an ___</i> needs a noun for a person that starts "
        "with a vowel sound (investor); <i>___ rates</i> needs a noun (literacy).")

PRE_Q = "Before you listen. How do you think the printing press changed people's lives? Write two ideas."
NOTE_ORDER = ("The lecture follows the order of the rows below: first books before the press, then Asia, Gutenberg's "
              "invention, his Bible and business, the spread of printing, an example, its effects and the conclusion.")
PRONOUN = "he"
EX_ROW = ("Example:<br>Before the press", "books copied by hand", "scribes in monasteries; months per book; very "
          "expensive")
FRAME_ROWS = ["Earlier inventions in Asia", "Gutenberg's invention", "The Gutenberg Bible", "Gutenberg's business",
              "Speed of spread", "Example: Luther, 1517", "Effects on science and language", "Professor's conclusion"]
QS = [
    ("What is the lecture mainly about?",
     ["Why Gutenberg became rich and famous",
      "How Chinese printing reached Europe",
      "How the printing press was developed and how it changed Europe",
      "The history of the Bible"]),
    ("According to the professor, what was true of books in Europe before the printing press?",
     ["They were copied by hand and were very expensive.",
      "They were printed with wooden blocks.",
      "They were written mainly in German.",
      "They were sold cheaply in markets."]),
    ("Why does the professor mention the Diamond Sutra and Bi Sheng?",
     ["To show that Gutenberg copied Chinese designs",
      "To show that printing existed in Asia before Gutenberg",
      "To explain how wooden blocks were made",
      "To argue that Korean printing was more advanced"]),
    ("According to the professor, what was Gutenberg's real achievement?",
     ["He invented paper.",
      "He was the first person to print with metal.",
      "He invented the first ink.",
      "He combined several technologies into one efficient system."]),
    ("About how many copies of the Gutenberg Bible survive today?",
     ["Around 50", "Around 180", "Around 250", "Around 1,500"]),
    ("What can be inferred about Gutenberg's business?",
     ["He became the richest printer in Germany.",
      "Other people profited more from his invention than he did.",
      "Fust worked for him as an assistant.",
      "He refused to sell his books."]),
    ("What happened after Luther wrote his ninety-five arguments in 1517?",
     ["The Church printed them to criticize him.",
      "He printed them himself in Mainz.",
      "They were reprinted and spread across Germany within weeks.",
      "They were kept secret for years."]),
    ("According to the lecture, how did printing help science?",
     ["Scientists no longer needed diagrams.",
      "Copernicus invented a new kind of press.",
      "Books about science were censored.",
      "Scientists could share identical copies, so errors could be corrected."]),
    ("Why did printing help to standardize languages?",
     ["Kings ordered everyone to speak one language.",
      "Printers needed one fixed spelling for each word.",
      "Scribes refused to copy local dialects.",
      "Latin disappeared completely."]),
    ("What is the professor's overall view of Gutenberg?",
     ["He deserves no credit, since printing came from Asia.",
      "He was a genius in business as well as technology.",
      "He didn't invent printing, but his system made knowledge widely available.",
      "His invention mattered mainly for religion."]),
]
KEY_3D = ["c", "a", "b", "d", "a", "b", "c", "d", "b", "c"]
WHY_3D = [
    ("Main idea", "Gutenberg didn't get rich (a); b and d are only small parts of the lecture."),
    ("Detail", "Scribes copied books by hand over months; wooden blocks (b) were used in China."),
    ("Purpose", "To show printing wasn't invented in Europe; nothing suggests Gutenberg copied Asian designs (a)."),
    ("Detail", "Metal type, oil-based ink and a press combined; Korea printed with metal type first (b)."),
    ("Detail", "He printed about 180 copies (b); around 50 survive today."),
    ("Inference", "Fust won the court case and ran a successful business; Gutenberg died with little money."),
    ("Detail", "Printers reprinted them, and copies spread across Germany in about two weeks."),
    ("Detail", "Identical copies meant errors could be corrected instead of copied again."),
    ("Detail", "Printers needed one spelling for each word; a, c and d are not mentioned."),
    ("Attitude", "He didn't invent printing or get rich, but he made knowledge cheap, fast and widespread."),
]
MAIN_IDEA = ("Gutenberg didn't invent printing, but by combining existing technologies into an efficient system he "
             "made books cheap and widespread, which changed religion, science and language in Europe.")
FRAME_KEY = [
    ["Earlier inventions in Asia", "Printing began in Asia", "China woodblocks; Diamond Sutra 868; Bi Sheng clay type "
     "~1040; Korea metal type 1377"],
    ["Gutenberg's invention", "Combined technologies into a system", "Mainz; goldsmith; metal type cast in molds + "
     "oil-based ink + wine press"],
    ["The Gutenberg Bible", "Famous first product", "~1455; ~180 copies; ~50 survive; paper and animal skin"],
    ["Gutenberg's business", "Great inventor, poor businessman", "Borrowed from Fust; court 1455; lost equipment; "
     "died 1468, little money"],
    ["Speed of spread", "Very fast", "By 1500: 250+ cities; ~20 million books; prices fell"],
    ["Example: Luther, 1517", "Press spread ideas fast", "95 arguments; reprinted; across Germany in ~2 weeks; "
     "best-selling author"],
    ["Effects on science and language", "Shared, corrected, standardized", "Identical copies → errors fixed; "
     "Copernicus 1543; fixed spellings"],
    ["Conclusion", "Knowledge cheap, fast, widespread", "Not the inventor of printing, not rich; compare to the "
     "internet"],
]

SPEAK_TITLE = "Museum curators' meeting"
SUMMARY_COVER = ("what books were like before the press, what Gutenberg actually achieved, what happened to his "
                 "business, the Luther example, and the professor's conclusion.")
HOW_TITLE = "How the meeting works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Curators:</b> read your card and plan a 1-minute pitch (2 min). <b>Director:</b> plan your questions.",
    "Each curator pitches for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the Director asks hard questions and curators respond to each other.",
    "The Director chooses FOUR objects and the centerpiece, and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: This object belongs in the room because <b>by 1500, printing had already spread to more "
            "than 250 cities</b>, and <b>this page is where that story began</b>.")
SITUATION = ('Your city museum is opening a new room called "Ideas on the Move," about inventions that changed how '
             "people share information. There is space for only FOUR of the five objects below, and one of them "
             "must be the centerpiece.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Curator", "A page from a Gutenberg Bible",
     "it marks the moment printing took off in Europe; visitors recognize the name, and the page is beautiful.",
     "Asia printed books centuries earlier, so is this too European a story?"),
    ("Curator", "The Diamond Sutra (a copy)",
     "the oldest dated printed book, from 868, shows that printing began in China and corrects a common myth.",
     "it is only a copy, and few visitors know what it is."),
    ("Curator", "Luther's 95 Theses (an early print)",
     "it shows how printing spread one man's ideas across Europe in weeks and changed history.",
     "it is a religious document, and some visitors may find it divisive."),
    ("Curator", "A 1920s radio",
     "radio let millions hear the same news at the same moment, including people who couldn't read.",
     "it has nothing to do with writing or printing, and many museums already show old radios."),
    ("Curator", "An early smartphone (2007)",
     "almost every visitor carries one; it links Gutenberg to today and will attract young visitors.",
     "it is too recent to judge its importance, and the room could feel like a phone store."),
]
CHAIR = ("Chair", "Museum Director",
         "give each curator 1 minute, then ask hard questions: What story does this object tell? Will visitors care? "
         "Does the room tell a complete story?",
         "At the end, choose FOUR objects and the centerpiece, and explain your decision in 30 seconds.")
USEFUL = ("Before this object existed, … / By the time…, … had already… / What makes it special is… / "
          "I see your point, but… / Above all, …")
STAGE4 = [
    'Meeting set-up (2 min): groups of up to six. Read the five "How the meeting works" steps and the example opening '
    "aloud. Hand out the role cards: five curators (Gutenberg Bible, Diamond Sutra, Luther's 95 Theses, 1920s radio, "
    "early smartphone) and one Museum Director. With smaller groups, leave out the radio first, then the smartphone, "
    "and ask the Director to choose three objects instead of four.",
    "Prep (2 min): curators read their card and prepare a 1-minute pitch. The Director prepares questions.",
    "Meeting (7 min): each curator pitches (1 min), then open discussion. The Director must choose four objects and "
    "the centerpiece, and justify the choice in 30 seconds.",
    "Feedback (1 min): each Director announces the choice and the deciding reason.",
]

GRAM_TITLE = "Narrative tenses"
GRAM_SHORT = "Narrative tenses"
DISC_PROMPT = "Discovery. Underline the past verb forms. In each sentence, which action happened first?"
DISC_EX = "Example: When the printed copies arrived, the scribe <b>had</b> already <b>finished</b> his copy."
DISCOVERY = [
    "By the time Gutenberg was born, printers in China had been using wooden blocks for centuries.",
    "While he was working as a goldsmith, he began experimenting with metal type.",
    "Gutenberg had borrowed large sums of money from a businessman named Johann Fust.",
    "By 1500, presses had been set up in more than two hundred and fifty European cities.",
    "He had probably intended them only for academic debate.",
    "According to one account, within two weeks, copies had spread across Germany.",
]
GT_HEAD = ["Tense", "Use"]
GT_ROWS = [
    ["Past simple: <b>invented, printed</b>", "The main events, in order"],
    ["Past continuous: <b>was working</b>", "A background action in progress when something happened"],
    ["Past perfect: <b>had borrowed</b>", "An earlier past event, before another past event"],
    ["Past perfect continuous: <b>had been using</b>", "A longer activity continuing up to a past moment"],
    ["<b>By the time… / By 1500</b> + past perfect", "Something completed before a point in the past"],
]
PARTB_PROMPT = "Complete each sentence with the correct past forms of the verbs in brackets."
PARTB_EX = ("Example: When the printed copies arrived, the scribes <i>(already / finish)</i> their work. → <b>had "
            "already finished</b>")
PARTB = [
    "Gutenberg ______ <i>(work)</i> as a goldsmith when he ______ <i>(start)</i> experimenting with metal type.",
    "By the time Luther ______ <i>(write)</i> his arguments, presses ______ <i>(exist)</i> for over sixty years.",
    "The scribe ______ <i>(copy)</i> the book for six months when the printed version ______ <i>(arrive)</i>.",
    "When Fust ______ <i>(take)</i> Gutenberg to court, Gutenberg ______ <i>(not / repay)</i> the loan.",
    "By 1500, around twenty million books ______ <i>(print)</i> in Europe.",
    "While monks ______ <i>(copy)</i> books by hand, a new machine ______ <i>(change)</i> everything.",
]
BUILD_EX = ("Example: was printing / the press / pages / day and night → <b>The press was printing pages day and "
            "night.</b>")
BUILD = [
    "had / Gutenberg / borrowed / a lot of money",
    "had been / for centuries / printing / Chinese printers",
    "had already / the copies / spread / across Germany",
    "was working / he / as a goldsmith",
    "were / copied / books / by hand",
]
KEY_5A = [
    "<i>was born</i>; <i>had been using</i> (happened first)",
    "<i>was working</i> (background, first); <i>began</i>",
    "<i>had borrowed</i> (before the court case)",
    "<i>had been set up</i> (before 1500)",
    "<i>had (probably) intended</i> (before the reprinting)",
    "<i>had spread</i> (before the two weeks ended)",
]
KEY_5B = [
    "was working / started",
    "wrote / had existed (had been in use)",
    "had been copying / arrived",
    "took / hadn't repaid",
    "had been printed",
    "were copying / changed",
]
KEY_5C = [
    "Gutenberg had borrowed a lot of money.",
    "Chinese printers had been printing for centuries.",
    "The copies had already spread across Germany.",
    "He was working as a goldsmith.",
    "Books were copied by hand.",
]
STAGE5 = [
    "Discovery (5 min): students underline the past verb forms in the six lecture extracts in Part A and decide which "
    "action happened first.",
    "Concept check (3 min): draw a timeline on the board: <i>Gutenberg borrows money → Fust takes him to court "
    '(1455)</i>. Ask "Which happened first? Which tense shows it?" (<i>had borrowed</i>). Contrast <i>was working</i> '
    "(background in progress) with <i>began</i> (main event), and <i>had been using</i> (a long activity up to a past "
    "moment). Point out that the past perfect is needed only when the order isn't already clear.",
    "Controlled practice (7 min): pairs complete the six sentences in Part B with the correct past forms.",
]

PROF = ("Professor Ferreira",
        "Historians often compare the internet to the printing press: both made information cheaper and faster to "
        "share, and both spread new ideas, but also false ones. Some people argue that online content should be more "
        "strictly controlled. Others say that any control is a form of censorship. Should governments do more to "
        "control what is published online? Why or why not?")
POST1 = ("Sophie",
         "Yes. False information spreads online faster than the truth, and it has real consequences, for example "
         "during elections or health crises. Platforms have shown that they can't control it themselves, so "
         "governments need to step in.")
POST2 = ("Kenji",
         "I disagree. History shows that rulers who controlled the press usually used that power to silence their "
         "critics. Luther's ideas would have been censored if the Church had been able to stop the printers.")
MODEL_POST = (
    "Sophie and Kenji both raise good points, but I think the real lesson of the printing press is about time. When "
    "printing first spread, Europe had no rules for it, and for decades, false stories circulated alongside "
    "important new ideas. Eventually, however, readers had learned to trust certain printers, and newspapers had "
    "developed standards. In other words, the problem was solved by literacy and good institutions, not mainly by "
    "censorship. Admittedly, we don't have decades to wait today, because false information can spread across the "
    "world in hours. Even so, I believe governments should invest in teaching people to check sources rather than "
    "deciding what can be published. That approach protects free speech while making false information less "
    "effective."
)
MODEL_WHY = ("Why it scores well: a new idea (education and institutions over time) instead of simply choosing "
             "Sophie or Kenji; narrative tenses (<i>first spread, had no rules, circulated, had learned, had "
             "developed</i>); a concession (<i>Admittedly… Even so</i>); lesson terms (<i>circulated, literacy</i>, "
             "and <i>censorship</i> from <i>censor</i>).")

EMAIL = ("Your local library plans to close its rare-books room, which holds several books printed in the 1500s, to "
         "save money. Write an email to the library director, Mr. Novak. In your email:",
         ["explain why the rare books matter to you or your community",
          "describe a time when you or someone you know used the library",
          "suggest another way the library could save money"],
         "Mr. Novak, Library Director")

TOPIC_ROW = "The printing press: how did Gutenberg's machine change the way ideas spread in Europe?"
GRAMMAR_ROW = ("Narrative tenses: past simple, past continuous, past perfect and past perfect continuous; <i>by the "
               "time / by 1500</i> + past perfect")
AIMS = ("By the end of the lesson, students can take structured notes on a 4-minute history lecture, summarize it in "
        "60 seconds, use 10 topic words with correct collocations, tell a story in the past with accurate narrative "
        "tenses, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the weak form of <i>had</i> /həd/ and the linking in <i>had been</i>"
HW_SETUP = ("Elicit polite language for disagreeing with a decision (<i>I understand that…, but I'd like to ask you "
            "to reconsider…</i>) and one creative way a library could save money.")

LECTURE_TITLE = "The Machine That Changed Europe"
SPEAKER = "Professor (male), introductory European history class."
LECTURE_START = "Good afternoon."
SECOND_HALF = ("Gutenberg's business, Luther and the effects", "But here's the irony.")
LECTURE = [
    "Good afternoon. Imagine you lived in Europe around the year 1400 and you wanted a book. You couldn't simply buy "
    "one. Books were copied by hand, usually by scribes working in monasteries, and a single book could take months "
    "to finish. Books were so expensive that a large library might own just a few hundred of them. Today, I want to "
    "tell the story of the machine that changed all that.",
    "First, let's be clear: printing wasn't invented in Europe. By the time Gutenberg was born, printers in China had "
    "been using wooden blocks for centuries. The oldest dated printed book we have, a Buddhist text called the "
    "Diamond Sutra, was printed in China in 868. Around 1040, a Chinese craftsman named Bi Sheng made movable type "
    "from baked clay, and in 1377, Korean printers produced a book with movable metal type. So what made "
    "Gutenberg's version different?",
    "Johannes Gutenberg grew up in the German city of Mainz. While he was working as a goldsmith, he began "
    "experimenting with metal type. His real achievement was combining several technologies into one efficient "
    "system: metal letters that could be cast quickly in a mold, an oil-based ink that stuck to metal, and a press "
    "adapted from the kind used to make wine. With this system, a small team could print pages far faster than any "
    "scribe could copy them.",
    "His most famous product was the Gutenberg Bible, completed around 1455. He printed about one hundred and eighty "
    "copies, and around fifty of them still exist today. They were so beautiful that buyers could hardly tell them "
    "apart from fine manuscripts.",
    "But here's the irony. Gutenberg was a brilliant inventor and a poor businessman. Gutenberg had borrowed large "
    "sums of money from a businessman named Johann Fust. In 1455, Fust took him to court to get his money back, and "
    "Gutenberg lost much of his equipment. Fust and his partner went on to run a very successful printing business. "
    "Gutenberg died in 1468, with little money and little fame.",
    "The technology itself, however, spread at astonishing speed. By 1500, presses had been set up in more than two "
    "hundred and fifty European cities. Historians estimate that around twenty million books had been printed. "
    "Prices fell dramatically, and books slowly became accessible to merchants, students and craftsmen, not just "
    "the rich.",
    "The best example of the press's power is Martin Luther. In 1517, Luther, a German monk and professor, wrote "
    "ninety-five arguments criticizing the Church. He had probably intended them only for academic debate. But "
    "printers quickly reprinted them. According to one account, within two weeks, copies had spread across Germany. "
    "Luther soon became the best-selling author in Europe, and the Church couldn't censor his ideas fast enough.",
    "The effects went far beyond religion. Scientists could now share identical copies of their data, diagrams and "
    "maps, so errors could be corrected instead of being copied again and again. When Copernicus published his book "
    "about the sun at the center of the universe in 1543, readers across Europe were studying the very same pages. "
    "Printing also helped to standardize languages. Printers needed one spelling for each word, and gradually, the "
    "language of printed books became the standard.",
    "So what's the lesson? Gutenberg didn't invent printing, and he didn't get rich from it. But by combining "
    "existing ideas into a system that worked, he made knowledge cheap, fast and widespread. Many historians compare "
    "that moment to the arrival of the internet, and next week, we'll test whether that comparison really holds.",
]
SUMMARY_MODEL = (
    "The lecture was about the printing press. Before it, books in Europe were copied by hand and were very "
    "expensive. The professor explained that printing had existed in China and Korea for centuries, but Gutenberg, a "
    "goldsmith from Mainz, combined metal type, oil-based ink and a press into one efficient system. He printed "
    "about 180 Bibles, but he had borrowed money from Johann Fust and lost much of his equipment in court. Printing "
    "spread quickly, and by 1500 presses had been set up in more than 250 cities. Luther's arguments spread across "
    "Germany in weeks, and printing also helped science and standardized languages. He concluded that Gutenberg made "
    "knowledge cheap, fast and widespread."
)
REPEAT = [
    "Books were copied by hand.",
    "Gutenberg didn't invent printing.",
    "He had borrowed money from a businessman.",
    "By 1500, presses had been set up in over two hundred and fifty cities.",
    "While he was working as a goldsmith, he began experimenting with metal type.",
    "Within two weeks, copies of Luther's arguments had spread across Germany.",
    "By combining existing ideas, he made knowledge cheap, fast and widespread.",
]

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why):
    return {"q": q, "a": a, "p": p, "quote": quote, "why": why}


READ_TITLE = "Before and After the Press"
READ_SUB = "How books were made, sold and read in late medieval Europe"
READ = [
    ("A", "Long before printing reached Europe, books were already big business. In the thirteenth and fourteenth "
          "centuries, the growth of universities in cities such as Paris and Bologna created a steady demand for "
          "textbooks. Monasteries, which had copied books by hand for centuries, could no longer keep up, and "
          "professional scribes working in city workshops took over much of the trade. Students who could not afford "
          "to buy a complete book could rent it in sections, copy each one, and return it, a system that allowed one "
          "approved copy to be reproduced many times. Universities appointed officials to check that the rented "
          "copies were accurate." " The result was a busy market in which books were bought, sold, rented and copied under official rules."),
    ("B", "Another change made printing possible in the first place: the arrival of paper. Parchment, made from "
          "animal skin, was strong but expensive; a single large book could require the skins of dozens of animals. "
          "Paper, invented in China, reached Europe through the Islamic world, and by the thirteenth century paper "
          "mills were operating in Spain and Italy. The Italian town of Fabriano became famous for paper of high "
          "quality. Without a cheap writing surface, a machine that could print hundreds of pages a day would have "
          "had little purpose, since the cost of materials would have kept books expensive." " Paper was also easier to produce in large quantities, since it was made from old linen rags rather "
          "than from animals."),
    ("C", "When printing arrived in the 1450s, it did not replace handwritten books overnight. For several decades, "
          "scribes and printers worked side by side, and some wealthy collectors refused to own printed books at "
          "all, considering them inferior. Early printed books were even designed to look like manuscripts, with "
          "spaces left for colored letters and decoration to be added by hand. Only gradually did readers come to "
          "accept that a printed book could be just as valuable as one copied by a skilled scribe. Some scribes, "
          "meanwhile, found new work preparing texts for the printers."),
    ("D", "By 1500, Venice had become one of the most important printing centers in Europe. There, the printer Aldus "
          "Manutius introduced a number of innovations that shaped the modern book. In 1501 he began publishing "
          "classical texts in a small format that could be carried easily, using a new sloping typeface that saved "
          "space on the page; this style is still known today as italic. His books were cheaper than large editions "
          "and were designed for private reading rather than study at a desk. Other printers soon copied both the "
          "format and the typeface." " Aldus also printed many Greek texts, which helped scholars across Europe study ancient authors."),
    ("E", "The economic effects of printing were significant. A study by the economist Jeremiah Dittmar, published "
          "in 2011, compared European cities that had adopted printing by 1500 with similar cities that had not. He "
          "found that cities with early printing presses grew considerably faster in the following century. Dittmar "
          "suggested that printing helped spread practical knowledge, such as accounting methods and commercial "
          "mathematics, which made merchants more efficient. Printed manuals on these subjects were among the most "
          "popular books of the period." " Not all historians accept that printing alone caused this growth, but the pattern is striking."),
    ("F", "Not everyone welcomed the new technology. Some scholars complained that printers produced books "
          "carelessly, spreading errors much faster than any scribe could. Religious and political authorities, "
          "meanwhile, soon realized that printed texts were harder to control than manuscripts, because hundreds of "
          "copies could be in circulation before anyone in power had read them. Lists of forbidden books began to "
          "appear in the sixteenth century, and in many places printers needed official permission before "
          "publishing. The press created a world of more readers, but also a world of new rules about what they "
          "were allowed to read."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("Universities increased the demand for books in medieval Europe.", "TRUE"),
     "items": [
         I("Parchment was cheaper to produce than paper.", "FALSE", "B", "Parchment, made from animal skin, was strong "
           "but expensive", "Parchment was the expensive option; paper was the cheap writing surface."),
         I("Paper from Fabriano was exported to England.", "NOT GIVEN", "B",
           "The Italian town of Fabriano became famous for paper of high quality",
           "We learn Fabriano's paper was famous, but nothing about where it was sold."),
         I("In the fifteenth century, some wealthy collectors preferred handwritten books.", "TRUE", "C",
           "some wealthy collectors refused to own printed books at all",
           "Refusing printed books means preferring manuscripts. The 1450s are in the fifteenth century."),
         I("Aldus Manutius designed his small books mainly for use in universities.", "FALSE", "D",
           "designed for private reading rather than study at a desk",
           "The passage says the opposite: private reading, not study."),
         I("The first list of forbidden books was produced in Venice.", "NOT GIVEN", "F",
           "Lists of forbidden books began to appear in the sixteenth century",
           "We know when the lists appeared, not where. Venice appears only in D."),
     ]},
    {"type": "matchinfo",
     "ex": ("a description of how students got textbooks without buying them", "A"),
     "items": [
         I("an explanation of why a cheaper material was necessary for printing", "B", "B",
           "Without a cheap writing surface, a machine that could print hundreds of pages a day would have had little "
           "purpose", "D mentions cheaper <i>books</i>, but not the material they were printed on."),
         I("an example of early printed books imitating older ones", "C", "C",
           "Early printed books were even designed to look like manuscripts",
           "D describes new designs, not printed books copying manuscripts."),
         I("a reference to a style of lettering still used today", "D", "D", "this style is still known today as italic",
           "No other paragraph mentions typefaces."),
         I("evidence that printing benefited trade", "E", "E", "made merchants more efficient",
           "A mentions <i>big business</i> before printing; E gives evidence of printing's effect."),
     ]},
    {"type": "summary",
     "title": "The press and its critics",
     "box": [("A", "grew"), ("B", "carelessly"), ("C", "control"), ("D", "permission"), ("E", "forbidden"),
             ("F", "shrank"), ("G", "carefully"), ("H", "translate"), ("I", "money"), ("J", "popular")],
     "ex": "A",
     "text": "Printing brought economic benefits: according to one study, cities with early presses {0} faster than "
             "similar cities. However, some scholars complained that printers worked {1}, so mistakes spread "
             "quickly. Authorities found printed texts more difficult to {2} than manuscripts, and in many places "
             "printers needed official {3} before publishing. Lists of {4} books appeared in the sixteenth century.",
     "items": [
         I("", "B", "F", "printers produced books carelessly",
           "<i>Carefully</i> (G) is the opposite; careless work explains why mistakes spread."),
         I("", "C", "F", "printed texts were harder to control than manuscripts",
           "<i>Translate</i> (H) is not mentioned anywhere in the passage."),
         I("", "D", "F", "printers needed official permission before publishing",
           "<i>Money</i> (I) does not follow <i>official</i>; the passage says permission."),
         I("", "E", "F", "Lists of forbidden books began to appear",
           "<i>Popular</i> (J) appears in E, about manuals, not about these lists."),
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
ws3 = ws(
    sec(4, "Academic lecture", "Listening · Note-taking"),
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
COVER = {'about': 'Before the fifteenth century, every book in Europe was copied by hand, so books were rare and expensive. Around 1450, Johannes Gutenberg combined several existing technologies into a printing press with movable metal type. Within fifty years, printers across Europe were producing books faster and more cheaply than ever before. Many historians compare this change to the arrival of the internet. In this lesson you will explore how printing worked, who benefited, and how it changed religion, science and everyday life.', 'facts': [('Melted letters', 'The word font comes from the French fonte, “something melted,” because printers cast their letters in hot metal.', 'Merriam-Webster and Oxford etymology of “font.”'),
    ('Upper and lower', 'Capital letters are called upper case because printers kept them in the upper of two wooden cases; small letters went in the lower case.', 'Etymology of “upper case,” Merriam-Webster.'),
    ('From the print shop', 'Stereotype and cliché were both printing words for a metal plate used to print the same text again and again.', 'Oxford English Dictionary etymologies.'),
    ('Proud to be a printer', 'Benjamin Franklin began his will with the words “I, Benjamin Franklin, of Philadelphia, printer.”', "Franklin's last will and testament, 1788 (Founders Online).")], 'words': [('scribe', 'n.', '/skraɪb/', 'a person who copied documents by hand before printing', 'The scribe spent months copying a single book.'),
    ('monastery', 'n.', '/ˈmɑː.nə.ster.i/', 'a building where monks live and work', 'The old monastery had a large library.'),
    ('movable type', 'n.', '/ˌmuː.və.bəl ˈtaɪp/', 'single letters that can be arranged and reused for printing', 'Movable type made it possible to print any text.'),
    ('typeface', 'n.', '/ˈtaɪp.feɪs/', 'a particular design of printed letters', 'Choose a clear typeface for your poster.'),
    ('goldsmith', 'n.', '/ˈɡoʊld.smɪθ/', 'a person who makes things from gold', 'The goldsmith made a ring for the wedding.'),
    ('craftsman', 'n.', '/ˈkræfts.mən/', 'a person skilled at making things by hand', 'The table was made by a local craftsman.'),
    ('manual', 'n.', '/ˈmæn.ju.əl/', 'a book that explains how to do or use something', 'Read the manual before you use the machine.'),
    ('handwritten', 'adj.', '/ˌhændˈrɪt.ən/', 'written by hand, not printed or typed', "She kept her grandmother's handwritten recipes.")], 'think': ['What invention of your lifetime has changed the way people get information the most?', 'Do you prefer printed books or screens for reading? Why?']}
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
        ["IELTS tasks practiced", f"Academic Reading: {READ_TYPES}"],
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
        'Note-frame set-up (1 min): read the four "How to take notes" steps aloud and point to the example row '
        "so students see the length of a note.",
        "Second listening, notes (6 min): read or play it again. Students complete the note frame (Part C).",
        "Questions (7 min): students answer the 10 questions in Part D from their notes only. No third listening.",
        "Pair check (5 min): partners compare notes and find one point one of them missed. Go through answers "
        "with the key, focusing on <i>why</i> distractors are wrong.",
    ]),
    stage(f"Stage 5 — Summary + {SPEAK_TITLE.lower()} (15 min)", [
        "60-second summary (3 min): 1 minute to plan from notes, then students summarize the lecture to a "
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
frame_key = tbl(["Section", "Claim", "Evidence / example"],
                [[f"{EX_ROW[0].replace('Example:<br>', '')} <i>(example)</i>", EX_ROW[1], EX_ROW[2]]] + FRAME_KEY,
                widths=["20%", "30%", "50%"])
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
    kcard("4C", "Listening — note frame (sample)", frame_key),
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
