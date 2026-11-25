"""Nudges and Behavioral Economics — how can small changes in design change what we choose? — Advanced (B2+/C1) TOEFL lesson.

Builds:
  advanced/Nudges_Behavioral_Economics_Student_Pack.pdf
  advanced/Nudges_Behavioral_Economics_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/nudges.py
"""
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
NOTE_ORDER = ("The lecture follows the order of the rows below: first a definition, then why nudges work, three tools "
              "with examples, the criticisms and the conclusion.")
PRONOUN = "she"
EX_ROW = ("Example:<br>Definition", "change the design of choices, not the options",
          "Thaler &amp; Sunstein, 2008; no bans, no big cost change")
FRAME_ROWS = ["Why nudges work", "Tool 1: defaults", "Example: organ donation", "Example: retirement savings",
              "Tool 2: social norms", "Tool 3: easy or noticeable", "Criticisms", "Professor's conclusion"]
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
FRAME_KEY = [
    ["Why nudges work", "We're human, not perfectly rational", "Inertia: stick with what's in place; impulsive: "
     "today > future"],
    ["Tool 1: defaults", "The most powerful tool", "What happens if you do nothing"],
    ["Example: organ donation", "Opt-out → far more donors", "2003 study: Germany (sign up) ~12% vs Austria "
     "(opt out) 99%+"],
    ["Example: retirement savings", "Automatic enrollment works", "US company: under 40% → over 85% of new "
     "employees"],
    ["Tool 2: social norms", "Tell people what others do", "UK 2011 tax letters: 9 out of 10 in your area pay "
     "on time"],
    ["Tool 3: easy or noticeable", "Small design, big effect", "Schiphol Airport: fly image in urinals; cleaning "
     "costs fell"],
    ["Criticisms", "Manipulation; small effects", "Must be transparent (Thaler); 2022 US study: ~1.5 points"],
    ["Conclusion", "A useful tool, not a cure-all", "Cheap, respect choice; defaults very effective; next: taxes"],
]

SPEAK_TITLE = "Design challenge"
SUMMARY_COVER = ("what a nudge is, why nudges work, one example of a default, one criticism, and the professor's "
                 "conclusion.")
HOW_TITLE = "How the design challenge works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Designers:</b> read your card and plan a 1-minute pitch (4 min). <b>Principal:</b> plan your questions.",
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
    'Challenge set-up (3 min): groups of up to six. Read the five "How the design challenge works" steps and the '
    "example opening aloud. Hand out the role cards: five designers (Placement, Default side dish, Social norm "
    "posters, Smaller plates, Traffic-light labels) and one School Principal. With smaller groups, leave out Smaller "
    "plates first, then Traffic-light labels.",
    "Prep (4 min): designers read their card and prepare a 1-minute pitch. The Principal prepares questions.",
    "Challenge (8 min): each designer pitches (1 min), then open discussion. The Principal must choose one nudge and "
    "justify the choice in 30 seconds.",
    "Feedback (2 min): each Principal announces the choice and the deciding reason.",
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
    "if the default were different, / more people / would / donate",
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
AIMS = ("By the end of the lesson, students can take structured notes on a 4-minute economics lecture, summarize it "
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
