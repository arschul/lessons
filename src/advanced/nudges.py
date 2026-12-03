"""Nudges and Behavioral Economics — how can small changes in design change what we choose? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Nudges_Behavioral_Economics_Student_Pack.pdf
  advanced/Nudges_Behavioral_Economics_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/nudges.py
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

SLUG = "Nudges_Behavioral_Economics"
TOPIC = "Nudges &amp; Behavioral Economics"
FOOT_TOPIC = "Nudges & Behavioral Economics"
GUIDE_KIND = "Guide"  # full "Teacher's Guide" is too long for one line with this title
LEDE = "Advanced TOEFL lesson — how can small changes in design change what people choose?"

INTERVIEW = [
    "Describe a time when you bought something you didn't really need. Why did you buy it?",
    "Do you find it easy to save money? What helps you, or what makes it difficult?",
    "Some apps send reminders to exercise, drink water or study. Do they work for you? Why or why not?",
    "Should supermarkets be allowed to put candy next to the checkout, where children can see it? Why?",
    'If you could change one of your habits with a small "push," which habit would it be? Why?',
]
SHORT_QS = "1, 2 and 5"

VOCAB = [
    ("incentive", "d"), ("default (option)", "a"), ("inertia", "h"), ("impulsive", "f"), ("opt out (of)", "j"),
    ("manipulate", "c"), ("rational", "g"), ("transparent", "b"), ("compliance", "i"), ("well-being", "e"),
]
DEFS = {
    "a": "what happens automatically if you do not choose something else",
    "b": "open and honest, with nothing hidden",
    "c": "to influence someone in a clever or unfair way",
    "d": "something, such as money, that encourages you to do something",
    "e": "the state of being healthy and happy",
    "f": "acting suddenly, without thinking about the results",
    "g": "based on clear thinking and reason, not on feelings",
    "h": "a tendency to do nothing or to avoid change",
    "i": "the act of obeying a rule or request",
    "j": "to choose not to take part in something",
}
EX0 = ("nudge", "a small push that changes behavior without forcing anyone")
BOX = ["incentive", "default", "inertia", "impulsive", "opt out", "manipulate", "rational", "transparent",
       "compliance", "well-being"]
STRUCK = "impulsive"
EX2B = "Example: Shoppers often make <b>impulsive</b> purchases at the checkout."
PARA = (
    "Traditional economics assumed that people are {1}: they compare their options carefully and choose what is "
    "best for them. In real life, we are affected by {2}, so we often keep whatever has already been chosen for us. "
    "That is why the {3} matters so much: when employees are enrolled in a savings plan automatically, very few "
    "bother to {4}. Governments also use nudges to increase {5} with rules, for example by reminding people that "
    "their neighbors pay their taxes on time. A nudge is different from an {6}, such as a cash bonus, because it "
    "doesn't change what each option costs. Supporters say nudges improve people's health and {7}. Critics worry "
    "that governments could use them to {8} citizens, so they insist that every nudge should be {9}, with nothing "
    "hidden."
)
PARA_KEY = ["rational", "inertia", "default", "opt out", "compliance", "incentive", "well-being", "manipulate",
            "transparent"]
KEY2B_WHY = ("3 vs 4: <i>the ___ matters</i> needs a noun (default); <i>bother to ___</i> needs a verb (opt out). 5: "
             "<i>compliance with</i> rules is a fixed collocation.")
PRON = ("<i>inertia</i> /ɪˈnərʃə/, <i>incentive</i> /ɪnˈsɛntɪv/, <i>compliance</i> /kəmˈplaɪəns/, "
        "<i>manipulate</i> /məˈnɪpjəˌleɪt/")
CLUE = ("Point out the clues that decide each gap: <i>such as a cash bonus</i> signals a reward (incentive); "
        "<i>with nothing hidden</i> defines transparent.")

PRE_Q = ("Before you listen. Why do people often fail to save money or eat well, even when they want to? Write two "
         "ideas.")
NOTES_EX = ("Origin of the term", "2008 book by Richard Thaler and Cass <b>Sunstein</b>")
NOTES = [
    ("Richard Thaler", "won the Nobel Prize in economics in @1"),
    ("Why nudges work", "we suffer from inertia<br>we are @2: we value rewards today much more than later"),
    ("Tool 1: defaults", "organ donation study from @3<br>Germany: only about @4 % donors; Austria: over @5 %"),
    ("Defaults and saving", "automatic enrollment: participation before = under @6 %"),
    ("Tool 2: social norms", "2011: British letters to people who hadn't paid their @7"),
    ("Tool 3: easy or noticeable", "an image of a @8 printed inside urinals"),
    ("Criticism", "2022 study: average effect about @9 percentage points"),
    ("Conclusion", "nudges are @10 and respect freedom of choice"),
]
LISTEN_KEY = [
    ("2017", "Thaler later won the Nobel Prize in economics, in 2017"),
    ("impulsive", "we're impulsive: we value rewards today much more than rewards in the future"),
    ("2003", "a famous 2003 study compared Germany… with neighboring Austria"),
    ("12 / twelve", "only about twelve percent of Germans had agreed to be donors"),
    ("99 / ninety-nine", "compared with over ninety-nine percent of Austrians"),
    ("40 / forty", "participation among new employees jumped from under forty percent"),
    ("taxes", "letters to people who hadn't paid their taxes"),
    ("fly", "an image of a fly was printed inside the men's urinals"),
    ("1.5 / one and a half", "about one and a half percentage points"),
    ("cheap", "nudges are cheap, they respect freedom of choice"),
]
QS = [
    ("What is the lecture mainly about?",
     ["Why governments should ban unhealthy food",
      "How small changes in the design of choices affect behavior",
      "The life and career of Richard Thaler",
      "How to calculate savings for retirement"]),
    ("Which of the following is a nudge, according to the professor?",
     ["Banning junk food in schools", "Raising taxes on soda", "Putting fruit at eye level in a cafeteria",
      "Paying people to exercise"]),
    ("What does the professor mean by inertia?",
     ["Our tendency to stick with whatever is already in place",
      "Our preference for rewards in the future",
      "Our habit of copying our neighbors",
      "Our fear of making mistakes"]),
    ("Why does the professor mention that Germany and Austria are culturally very similar?",
     ["To explain why both countries have low donation rates",
      "To show that the difference is probably caused by the default, not by culture",
      "To argue that Austria should copy Germany",
      "To describe the history of organ donation"]),
    ("What happened when one company made retirement plan enrollment automatic?",
     ["Workers complained, and most of them opted out.",
      "Participation fell to under forty percent.",
      "Workers saved more, but only for one year.",
      "Participation among new employees rose to over eighty-five percent."]),
    ("In the British tax letters, what made the biggest difference?",
     ["A line saying that most people in the area pay on time",
      "A warning about fines", "A reminder of the deadline", "A personal signature"]),
    ("What can be inferred from the example of the fly in the urinals?",
     ["Nudges work only in airports.",
      "Men were fined for spilling.",
      "A small change in design can have a large effect on behavior.",
      "The cleaning staff designed the image."]),
    ("How does Thaler respond to the criticism that nudges are manipulative?",
     ["He admits that all nudges are manipulative.",
      "He says governments should keep nudges secret.",
      "He says only companies should use nudges.",
      "He says nudges should be transparent, so people can see them and choose differently."]),
    ("What did the 2022 study of government nudge units find?",
     ["Nudges had no effect at all.",
      "Nudges worked, but the average effect was smaller than in earlier academic studies.",
      "Nudges worked better than taxes.",
      "Most nudges were illegal."]),
    ("What is the professor's overall view of nudges?",
     ["They can solve almost every social problem.",
      "They are dishonest and should be banned.",
      "They are useful tools, but not enough on their own.",
      "They work only in Europe."]),
]
KEY_3D = ["b", "c", "a", "b", "d", "a", "c", "d", "b", "c"]
WHY_3D = [
    ("Main idea", "a is the opposite of a nudge; c and d are minor details."),
    ("Detail", "A nudge changes the design of a choice without bans (a) or big cost changes (b, d)."),
    ("Detail", "Inertia = sticking with what is already in place; b is the opposite of being impulsive."),
    ("Purpose", "Similar cultures mean the default probably explains the 12% vs 99% gap."),
    ("Detail", "Participation jumped from under 40% to over 85%; workers did not opt out (a)."),
    ("Detail", "The norm line (nine out of ten pay on time) worked better; fines (b) are not mentioned."),
    ("Inference", '"A small design change; a big effect." a, b and d are not stated.'),
    ("Detail", "Nudges should be transparent: you can always see them and choose differently."),
    ("Detail", "They worked, but by only about 1.5 points, much less than in academic studies."),
    ("Attitude", '"A tool, not a solution to everything"; she defends nudges, so b is wrong.'),
]
MAIN_IDEA = ("Nudges, especially defaults, change behavior cheaply by working with human habits like inertia, but "
             "they must be transparent, and they are not enough on their own.")

SPEAK_TITLE = "Design challenge"
SUMMARY_COVER = ("what a nudge is, why nudges work, one example of a default, one criticism, and the professor's "
                 "conclusion.")
HOW_TITLE = "How the design challenge works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Designers:</b> read your card and plan a 1-minute pitch (2 min). <b>Principal:</b> plan your questions.",
    "Each designer pitches for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the Principal asks hard questions and designers respond to each other.",
    "The Principal chooses ONE nudge to test and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: If we moved the fruit next to the cashier, <b>students would see it at the moment they "
            "decide</b>. If the canteen had tried this last year, <b>we would already have the results</b>.")
SITUATION = ("Your school canteen sells far more fries and soda than fruit and water. The principal wants to test ONE "
             "nudge next month. Nothing can be banned, and prices must stay the same.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Designer", "Placement: move the food",
     "put fruit and water at eye level next to the cashier and the fries at the back; it is cheap and well tested.",
     "students who want fries will still find them, and the whole canteen must be reorganized."),
    ("Designer", "A new default side dish",
     "every meal comes with a salad automatically; students have to ask if they want fries instead.",
     "some students may feel tricked, and uneaten salads could increase food waste."),
    ("Designer", "Social norm posters",
     "posters show that most students choose water with lunch, so peer pressure works in a positive direction.",
     "if the claim isn't true yet, the posters are dishonest, and teenagers may ignore them."),
    ("Designer", "Smaller plates",
     "smaller plates mean smaller portions of everything, with no new rules and no complaints about choice.",
     "students may simply go back for more, and it doesn't make the food any healthier."),
    ("Designer", "Traffic-light labels",
     "green, yellow and red labels make the healthy choice easy to see in a few seconds.",
     "students may ignore the labels, and mixed dishes are hard to label fairly."),
]
CHAIR = ("Chair", "School Principal",
         "give each designer 1 minute, then ask hard questions: Is this a nudge or a rule? Is it honest? How will we "
         "know if it worked?",
         "At the end, choose ONE nudge to test and explain your decision in 30 seconds.")
USEFUL = ("If we tried…, students would… / The main advantage is… / That would only work if… / I see what you mean, "
          "but… / What if…?")
STAGE4 = [
    'Challenge set-up (2 min): groups of up to six. Read the five "How the design challenge works" steps and the '
    "example opening aloud. Hand out the role cards: five designers (Placement, Default side dish, Social norm "
    "posters, Smaller plates, Traffic-light labels) and one School Principal. With smaller groups, leave out Smaller "
    "plates first, then Traffic-light labels.",
    "Prep (2 min): designers read their card and prepare a 1-minute pitch. The Principal prepares questions.",
    "Challenge (7 min): each designer pitches (1 min), then open discussion. The Principal must choose one nudge and "
    "justify the choice in 30 seconds.",
    "Feedback (1 min): each Principal announces the choice and the deciding reason.",
]

GRAM_TITLE = "Second, third and mixed conditionals"
GRAM_SHORT = "Conditionals"
DISC_PROMPT = "Discovery. Underline both verbs in each conditional. Present, past, or both?"
DISC_EX = "Example: If the fruit <b>were</b> at eye level, students <b>would buy</b> more of it. (present)"
DISCOVERY = [
    "If people were perfectly rational, the way choices are presented wouldn't matter.",
    "If Germany had used an opt-out system, its donation rate would probably have been much higher.",
    "If people were better at planning, many of them wouldn't have ended up with so little money for retirement.",
    "If the company hadn't changed the default, many of those workers wouldn't have enough savings today.",
    "If every letter had simply asked people to pay, fewer people would have paid on time.",
    "If governments relied only on nudges, they would miss the biggest problems.",
]
GT_HEAD = ["Type", "Form (p.p. = past participle)"]
GT_ROWS = [
    ["Second: unreal <b>now</b>", "If + past simple, <b>would</b> + verb"],
    ["Third: unreal <b>past</b>", "If + <b>had</b> + p.p., <b>would have</b> + p.p."],
    ["Mixed: past → <b>now</b>", "If + <b>had</b> + p.p., <b>would</b> + verb"],
    ["Mixed: general fact → <b>past</b>", "If + past simple, <b>would have</b> + p.p."],
    ["<b>could / might</b> can replace <i>would</i>", "Never use <i>would</i> in the <i>if</i> clause."],
]
PARTB_PROMPT = "Write one conditional sentence for each situation. Choose the right type."
PARTB_EX = ("Example: I didn't save, so I'm broke. → <b>If I had saved, I wouldn't be broke.</b>")
PARTB = [
    "I don't have a savings plan, so I can't retire early.",
    "The gym didn't send reminders, so many members stopped going.",
    "She didn't join the pension plan at 25, so she has little money now.",
    "People aren't rational, so they made the same mistake again last year.",
    "Our country doesn't have an opt-out system, so few people are donors.",
    "The letter didn't mention the neighbors, so fewer people paid on time.",
]
BUILD_EX = "Example: if I had time, / I / would / exercise more → <b>If I had time, I would exercise more.</b>"
BUILD = [
    "if I were richer, / would / I / save more",
    "if they had / chosen differently, / would have / they / saved more",
    "if she had joined at 25, / have / she / would / more money now",
    "would / more people / donate / if the default were different,",
    "if the letter had been clearer, / would have / more people / paid on time",
]
KEY_5A = [
    "<i>were… wouldn't matter</i> (second: present)",
    "<i>had used… would have been</i> (third: past)",
    "<i>were… wouldn't have ended up</i> (mixed: present → past)",
    "<i>hadn't changed… wouldn't have</i> (mixed: past → present)",
    "<i>had asked… would have paid</i> (third: past)",
    "<i>relied… would miss</i> (second: present)",
]
KEY_5B = [
    "If I had a savings plan, I could retire early.",
    "If the gym had sent reminders, fewer members would have stopped going.",
    "If she had joined the pension plan at 25, she would have more money now.",
    "If people were rational, they wouldn't have made the same mistake again last year.",
    "If our country had an opt-out system, more people would be donors.",
    "If the letter had mentioned the neighbors, more people would have paid on time.",
]
KEY_5C = [
    "If I were richer, I would save more.",
    "If they had chosen differently, they would have saved more.",
    "If she had joined at 25, she would have more money now.",
    "If the default were different, more people would donate.",
    "If the letter had been clearer, more people would have paid on time.",
]
STAGE5 = [
    "Discovery (5 min): students underline both verbs in the six conditionals from the lecture in Part A and decide "
    "whether each one is about the present, the past or both.",
    'Concept check (3 min): take sentence 2 and ask "Did Germany use an opt-out system? Was the rate higher?" (No and '
    'no: an unreal past.) Then take sentence 4: "Did the company change the default? Do the workers have savings '
    'now?" (Yes and yes: the sentence imagines a different past and a different present.) Go through the table and '
    "stress that the <i>if</i> clause never contains <i>would</i>.",
    "Controlled practice (7 min): pairs write one conditional for each situation in Part B, choosing the right type.",
]

PROF = ("Professor Haddad",
        "Some countries automatically register every adult as an organ donor unless they opt out. Supporters say this "
        "saves thousands of lives at almost no cost. Critics say that decisions about our own bodies should require "
        "active consent, not silence. Should countries switch to an opt-out system for organ donation? Why or why not?")
POST1 = ("Priya",
         "Yes. In surveys, most people say they would donate, but they never get around to signing up. An opt-out "
         "system simply matches the law to what people already want, and anyone who disagrees can still say no.")
POST2 = ("Omar",
         "No. Silence is not the same as agreement. Some people, especially older or less educated citizens, might "
         "never learn about the system, so their organs could be taken without real consent.")
MODEL_POST = (
    "Priya and Omar both make strong points, but I think the debate ignores families. Even in opt-out countries, "
    "doctors usually talk to relatives before removing organs. If families weren't consulted, many would feel that "
    "the decision had been taken from them. Instead of a simple default, I would support a system where everyone "
    "must make an active choice when they renew a driver's license or ID card. If my country had introduced this "
    "system ten years ago, far more people would be registered today, and nobody could say they had been "
    "manipulated. Admittedly, a required choice is harder to organize than a default. However, it protects people's "
    "well-being and their freedom at the same time."
)
MODEL_WHY = ("Why it scores well: a new idea (a required active choice) instead of simply choosing Priya or Omar; "
             "three conditionals, including a mixed one (<i>If my country had introduced… would be registered "
             "today</i>); a concession (<i>Admittedly… However</i>); lesson terms (<i>default, manipulated, "
             "well-being</i>).")

EMAIL = ("Your company has announced that, from next month, it will automatically put 5% of every employee's salary "
         "into a retirement savings plan unless they opt out. Write an email to the HR manager, Ms. Rossi. In your "
         "email:",
         ["say what you think of the change",
          "ask one question about how the plan works",
          "suggest one way to explain the change clearly to employees"],
         "Ms. Rossi, HR Manager")

TOPIC_ROW = "Nudges and behavioral economics: how can small changes in design change what people choose?"
GRAMMAR_ROW = ("Second, third and mixed conditionals: <i>If people were…, they would…; If Germany had used…, it would "
               "have…; If the company hadn't…, they wouldn't have… today</i>")
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute economics lecture, summarize it "
        "in 60 seconds, use 10 topic words with correct collocations, imagine unreal present and past situations with "
        "second, third and mixed conditionals, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the weak forms in <i>would have</i> /ˈwʊdəv/ and <i>wouldn't have</i> /ˈwʊdntəv/"
HW_SETUP = ("Elicit polite language for asking questions (<i>Could you clarify whether…?</i>) and one reason someone "
            "might choose to opt out.")

LECTURE_TITLE = "A Gentle Push"
SPEAKER = "Professor (female), introductory behavioral economics class."
LECTURE_START = "Okay, let's begin."
SECOND_HALF = ("social norms, design and the criticisms", "The second tool is social norms.")
LECTURE = [
    "Okay, let's begin. Here's a question. Why do so many people promise themselves they'll save money, eat better "
    "or exercise more, and then don't? Traditional economics assumed that people are rational: we compare our "
    "options and choose what's best for us. If people were perfectly rational, the way choices are presented "
    "wouldn't matter. But it does matter, enormously. Today's topic is the nudge.",
    "The term was made popular by the economist Richard Thaler and the legal scholar Cass Sunstein in their 2008 "
    "book, Nudge. A nudge is any change in the way choices are designed that predictably changes behavior, without "
    "banning any options or significantly changing their cost. Putting fruit at eye level in a cafeteria is a nudge. "
    "Banning junk food is not. Thaler later won the Nobel Prize in economics, in 2017, partly for this work.",
    "So why do nudges work? Because we're human. We suffer from inertia: we tend to stick with whatever is already in "
    "place. And we're impulsive: we value rewards today much more than rewards in the future. Nudges don't fight "
    "these tendencies. They use them.",
    "The most powerful tool is the default, what happens if you do nothing. Consider organ donation. In some "
    "countries, you have to sign up to become a donor; in others, everyone is a donor unless they opt out. A famous "
    "2003 study compared Germany, where you had to sign up, with neighboring Austria, where you had to opt out. Only "
    "about twelve percent of Germans had agreed to be donors, compared with over ninety-nine percent of Austrians. "
    "And the two countries are culturally very similar. If Germany had used an opt-out system, its donation rate "
    "would probably have been much higher.",
    "Defaults work for saving, too. If people were better at planning, many of them wouldn't have ended up with so "
    "little money for retirement. In the United States, many companies used to require workers to sign up for "
    "retirement plans. When one company made enrollment automatic, participation among new employees jumped from "
    "under forty percent to over eighty-five percent. If the company hadn't changed the default, many of those "
    "workers wouldn't have enough savings today.",
    "The second tool is social norms: telling people what others do. In 2011, the British government tested letters "
    "to people who hadn't paid their taxes. Some letters simply asked them to pay. Others added one line: nine out of "
    "ten people in your area pay their tax on time. The second kind worked noticeably better. If every letter had "
    "simply asked people to pay, fewer people would have paid on time.",
    "The third tool is making the right choice easy or noticeable. A famous example comes from Amsterdam's Schiphol "
    "Airport, where an image of a fly was printed inside the men's urinals. Men aimed at it, and cleaning costs "
    "reportedly fell. A small design change; a big effect.",
    "Now, nudges have critics. Some say they're manipulative: governments influencing us without our knowledge. "
    "Thaler's answer is that nudges should be transparent: you should always be able to see them and choose "
    "differently. Other critics point to the evidence. A 2022 study of government nudge units in the United States "
    "found that their nudges worked, but the average effect was much smaller than in earlier academic studies, about "
    "one and a half percentage points. If governments relied only on nudges, they would miss the biggest problems.",
    "So here's my view. Nudges are cheap, they respect freedom of choice, and some of them, like defaults, are "
    "remarkably effective. But they're a tool, not a solution to everything. Next week, we'll look at what happens "
    "when a nudge isn't enough and governments need stronger tools, like taxes.",
]
SUMMARY_MODEL = (
    "The lecture was about nudges: changes in the way choices are designed that change behavior without banning "
    "options or changing costs. The idea was made popular by Richard Thaler and Cass Sunstein in 2008. Nudges work "
    "because people suffer from inertia and are impulsive. The professor described three tools. Defaults are the most "
    "powerful: Austria, where people have to opt out, has far more organ donors than Germany, and automatic "
    "enrollment raised retirement savings. Social norms helped in British tax letters, and simple design, like a fly "
    "in a urinal, also works. Critics say nudges can be manipulative and their effects are small, so she concluded "
    "that nudges are useful but not enough on their own."
)
REPEAT = [
    "We're human, not machines.",
    "Defaults are surprisingly powerful.",
    "Most people stick with what's already in place.",
    "Nine out of ten people in your area pay their tax on time.",
    "If people were perfectly rational, the design of choices wouldn't matter.",
    "If Germany had used an opt-out system, its donation rate would have been higher.",
    "Nudges are cheap and respect freedom of choice, but they're not a solution to everything.",
]

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why, opts=None):
    d = {"q": q, "a": a, "p": p, "quote": quote, "why": why}
    if opts:
        d["opts"] = opts
    return d


READ_TITLE = "Beyond the Nudge"
READ_SUB = "Critics and allies of behavioral policy"
READ = [
    ("A", "When the economist Richard Thaler and the legal scholar Cass Sunstein published <i>Nudge</i> in 2008, they "
          "offered governments an attractive idea. Instead of banning choices or changing prices, policymakers could "
          "change the way choices are presented, gently steering people toward decisions that would make their lives "
          "better." " The authors called this philosophy libertarian paternalism: people remain free to choose, but the "
          "options are arranged to help them. Within a few years, governments in Britain, the United States, Australia and elsewhere had set up "
          "special teams to apply these ideas, and Thaler later received the Nobel Prize in economics, in 2017, "
          "partly for this work. The book sold widely and introduced terms that are now common in policy debates."),
    ("B", "Sunstein had the chance to test the approach from inside government. Between 2009 and 2012 he led the White "
          "House office responsible for reviewing federal regulations, where he encouraged agencies to simplify "
          "forms, set helpful default options and present information more clearly. Supporters praised the low cost "
          "of such changes; a confusing form, they argued, can be as much of a barrier as a high fee. Critics, "
          "however, questioned whether officials should decide which choices are good for citizens." " Sunstein replied that some arrangement of choices is unavoidable, so it is better to design it "
          "carefully than to leave it to chance."),
    ("C", "Thaler, for his part, began to draw attention to the opposite of a nudge. He used the word sludge for "
          "designs that make beneficial actions harder, such as long application forms for government support, or "
          "subscriptions that are easy to start but difficult to cancel. In his view, removing sludge is often just "
          "as important as adding nudges, and it may be less controversial, since few people defend unnecessary "
          "paperwork. Some governments have since begun to measure how long their own forms take to complete." " Thaler has suggested that organizations review their processes regularly to find and remove such "
          "obstacles."),
    ("D", "Not all behavioral scientists agree that nudging is the best approach. The German psychologist Gerd "
          "Gigerenzer has argued that nudges treat people as if they cannot learn. He prefers to help people "
          "understand risks and statistics for themselves, so that they can make good decisions without being "
          "steered. His colleague Ralph Hertwig has called this alternative approach boosting. A nudge, in Hertwig's "
          "description, changes the environment; a boost changes the person's skills, and its effects should last "
          "even when the environment changes again. Teaching people to read food labels, for example, would count "
          "as a boost." " Gigerenzer has spent years studying how doctors and patients misunderstand medical statistics, which "
          "convinced him that such skills can be taught."),
    ("E", "A further debate concerns how large the effects of nudges really are. In 2022, a review that combined the "
          "results of more than 200 studies reported that nudges had a moderate effect on behavior. Other "
          "researchers soon pointed out that studies with disappointing results are less likely to be published. "
          "When they adjusted for this problem, the average effect became much smaller, and in some areas it almost "
          "disappeared. The exchange was widely discussed and led to calls for larger, more transparent studies." " Supporters of nudging accepted some of the criticism but noted that certain nudges, such as "
          "defaults, still showed strong effects."),
    ("F", "None of this means that nudges are useless. Default options for pension savings, for example, have "
          "produced large and lasting effects in many countries. But the debate has made the field more modest. "
          "Many researchers now see nudges as one tool among several, to be tested carefully, combined with "
          "education and, where necessary, with traditional rules and incentives. The question is no longer whether "
          "nudges work, but when, for whom and at what cost." " Answering those questions will require patient research rather than bold promises."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("<i>Nudge</i> was written by an economist and a legal scholar.", "TRUE"),
     "items": [
         I("Governments in several countries created teams to apply nudge ideas.", "TRUE", "A",
           "had set up special teams to apply these ideas",
           "Britain, the US, Australia and others = several countries."),
         I("Thaler received the Nobel Prize in the same year <i>Nudge</i> was published.", "FALSE", "A",
           "received the Nobel Prize in economics, in 2017",
           "The book came out in 2008 and the prize in 2017."),
         I("Thaler believes sludge is mostly created deliberately by companies.", "NOT GIVEN", "C",
           "He used the word sludge for designs that make beneficial actions harder",
           "Thaler defines sludge and gives examples, but says nothing about whether it is deliberate."),
         I("According to Hertwig, the effects of a boost should continue after the environment changes.", "TRUE", "D",
           "its effects should last even when the environment changes again", "A direct paraphrase."),
         I("The 2022 review combined the results of fewer than 100 studies.", "FALSE", "E",
           "combined the results of more than 200 studies", "More than 200, not fewer than 100."),
     ]},
    {"type": "features",
     "people": [("A", "Richard Thaler"), ("B", "Cass Sunstein"), ("C", "Gerd Gigerenzer"), ("D", "Ralph Hertwig")],
     "ex": ("received a major international prize partly for work on nudges", "A"),
     "items": [
         I("encouraged simpler government forms while working inside the US government", "B", "B",
           "he encouraged agencies to simplify forms",
           "Thaler (A) criticizes long forms as sludge, but only Sunstein worked inside government."),
         I("criticized nudges for treating people as unable to learn", "C", "D",
           "nudges treat people as if they cannot learn",
           "Hertwig (D) named the alternative; the criticism itself is Gigerenzer's."),
         I("introduced a term for designs that make good choices more difficult", "A", "C",
           "He used the word sludge for designs that make beneficial actions harder",
           "Hertwig (D) also introduced a term, <i>boosting</i>, but it means teaching skills."),
         I("distinguished between changing the environment and changing people's skills", "D", "D",
           "A nudge, in Hertwig's description, changes the environment; a boost changes the person's skills",
           "Gigerenzer (C) prefers teaching, but the passage gives this distinction to Hertwig."),
     ]},
    {"type": "mc",
     "ex": ("When was <i>Nudge</i> first published?", ["2002", "2008", "2012", "2017"], "B"),
     "items": [
         I("According to paragraph B, supporters of Sunstein's changes argued that", "C", "B",
           "a confusing form, they argued, can be as much of a barrier as a high fee",
           "A and B are not argued. D is the critics' concern, not the supporters'.",
           ["fees should be raised to change behavior.", "regulations should be removed completely.",
            "a confusing form can stop people as much as a high cost.", "officials should not decide what is good for citizens."]),
         I("Why may removing sludge be less controversial than adding nudges?", "B", "C",
           "since few people defend unnecessary paperwork",
           "A, C and D are not mentioned. Measuring forms (end of C) is a result, not the reason.",
           ["It costs governments nothing.", "Few people defend unnecessary paperwork.",
            "It was approved by Congress.", "It increases government income."]),
         I("What happened when researchers adjusted the 2022 review for unpublished studies?", "D", "E",
           "the average effect became much smaller",
           "A is the opposite. B and C are not mentioned; there were calls for new studies, not a withdrawal.",
           ["The average effect became larger.", "The number of studies doubled.", "The review was withdrawn.",
            "The average effect became much smaller."]),
         I("What is the writer's overall view in paragraph F?", "A", "F",
           "Many researchers now see nudges as one tool among several",
           "B is contradicted by the first sentence. C and D go further than the passage.",
           ["Nudges are one useful tool among several.", "Nudges should be abandoned.",
            "Nudges always work better than rules.", "Education has no effect on behavior."]),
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
COVER = {'about': "Why do we buy snacks we didn't plan to buy, or forget to save for the future? Behavioral economics studies how real people make decisions, often quickly and not always rationally. One of its best-known ideas is the nudge: a small change in how choices are presented that makes a better choice easier, without forcing anyone. Governments and companies now use nudges everywhere. In this lesson you will explore how nudges work, when they help, and when they cross the line into manipulation.", 'facts': [('The Nudge Unit', 'In 2010, the UK government created the Behavioural Insights Team, often called the Nudge Unit, to apply these ideas to public policy.', 'UK Behavioural Insights Team, history.'),
    ('Piano stairs', 'In a 2009 Volkswagen experiment in Stockholm, stairs that played piano notes attracted 66% more people than usual, according to the company.', 'Volkswagen “The Fun Theory” campaign, 2009 (company figure, not a scientific study).'),
    ('Your neighbors pay on time', 'UK tax letters that told people most of their neighbors had already paid led more people to pay on time.', 'Behavioural Insights Team trials with HMRC, 2011–2012.'),
    ('A Nobel winner on screen', 'Richard Thaler, who won the 2017 Nobel Prize in economics, appears as himself in the film <i>The Big Short</i> (2015), explaining a decision-making error.', 'The Big Short (2015) credits; Nobel Prize 2017.')], 'words': [('policymaker', 'n.', '/ˈpɑː.lə.siˌmeɪ.kɚ/', 'a person who decides government plans and rules', 'Policymakers want to reduce traffic in the city.'),
    ('steer', 'v.', '/stɪr/', 'to guide someone or something in a direction', 'The teacher steered the discussion back to the topic.'),
    ('subscription', 'n.', '/səbˈskrɪp.ʃən/', 'money paid regularly to receive a service', 'I canceled my music subscription.'),
    ('cafeteria', 'n.', '/ˌkæf.əˈtɪr.i.ə/', 'a restaurant where you choose food and carry it to a table', 'The school cafeteria serves lunch at noon.'),
    ('paternalism', 'n.', '/pəˈtɝː.nəl.ɪ.zəm/', 'making decisions for people because you think it is good for them', 'Critics called the new law an example of paternalism.'),
    ('tendency', 'n.', '/ˈten.dən.si/', 'a likelihood of behaving in a particular way', 'He has a tendency to arrive late.'),
    ('predictably', 'adv.', '/prɪˈdɪk.tə.bli/', 'in a way that is easy to expect', 'Predictably, the stores were crowded the week before Christmas.'),
    ('unavoidable', 'adj.', '/ˌʌn.əˈvɔɪ.də.bəl/', 'impossible to prevent', 'The delay was unavoidable because of the storm.')], 'think': ["Think of a time a shop or app made you buy or do something you hadn't planned. How did it do it?", 'Is it acceptable for governments to influence our choices without telling us? Why or why not?']}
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
