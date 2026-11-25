"""Sleep and Memory — what does the brain do while we sleep? — Advanced (B2+/C1) TOEFL lesson.

Builds:
  advanced/Sleep_and_Memory_Student_Pack.pdf
  advanced/Sleep_and_Memory_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/sleep_and_memory.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from lesson_kit import (header, sec, part, L, kcard, nlist, stage, build,
                        ws, ex, wordbox, tbl, note, kgrid, pair)

LEVEL, PILL = "Advanced", "B2+ / C1"

# ═════════════════════════════ LESSON CONTENT ═══════════════════════════════

SLUG = "Sleep_and_Memory"
TOPIC = FOOT_TOPIC = "Sleep and Memory"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — what does the brain do while we sleep, and should school start later?"

INTERVIEW = [
    "How many hours do you usually sleep on a school or work night? Is it enough for you? Why or why not?",
    "Describe a time when you didn't get enough sleep before something important. What happened?",
    "Some people say naps during the day are a waste of time. Do you agree? Why?",
    "Do you think phones and other screens make it harder for people to sleep well? Give an example.",
    "Are you a morning person or a night person? How does that affect your studies or work?",
]
SHORT_QS = "1, 2 and 5"

# 2 — vocabulary
VOCAB = [
    ("consolidate (memories)", "e"), ("sleep-deprived", "b"), ("circadian rhythm", "h"), ("alert", "a"),
    ("retain (information)", "j"), ("cognitive", "c"), ("chronic", "g"), ("impair", "d"),
    ("drowsy", "i"), ("restorative", "f"),
]
DEFS = {
    "a": "awake, paying attention and able to think quickly",
    "b": "not getting enough sleep",
    "c": "connected with thinking, learning and remembering",
    "d": "to make something weaker or less effective",
    "e": "to make something stronger and more stable",
    "f": "giving you back your energy and health",
    "g": "lasting a long time or happening again and again",
    "h": "the body's natural 24-hour cycle of sleeping and waking",
    "i": "tired and almost asleep",
    "j": "to keep something in your memory",
}
EX0 = ("nap", "a short sleep during the day")
BOX = ["consolidate", "sleep-deprived", "circadian rhythm", "alert", "retain",
       "cognitive", "chronic", "impair", "drowsy", "restorative"]
STRUCK = "drowsy"
EX2B = "Example: Many students feel <b>drowsy</b> in their first class of the day."
PARA = (
    "During deep sleep, the brain replays the day's events and works to {1} new memories, turning fragile "
    "traces into stable, long-term ones. That is why you can still {2} the information a week later. Students "
    "who are {3} before an exam often perform worse than they expect, because even one short night can {4} "
    "attention and reaction time, and {5} lack of sleep, night after night for months, is linked to serious "
    "health problems. Teenagers face an extra challenge: during adolescence, their {6} shifts later, so they naturally "
    "fall asleep and wake up later. A full night of deep, {7} sleep leaves you {8} and ready to learn, and it "
    "improves almost every {9} skill, from memory to problem-solving."
)
PARA_KEY = ["consolidate", "retain", "sleep-deprived", "impair", "chronic", "circadian rhythm",
            "restorative", "alert", "cognitive"]
KEY2B_WHY = ('1 vs 2: <i>consolidate</i> = make memories stable ("turning fragile traces into stable ones"); '
             '<i>retain</i> = keep information ("still ___ the information a week later"). 3 vs 8: being '
             "<i>sleep-deprived</i> hurts exam results; being <i>alert</i> helps.")
PRON = ("<i>circadian</i> /sərˈkeɪdiən/, <i>cognitive</i> /ˈkɑɡnətɪv/, <i>chronic</i> /ˈkrɑnɪk/, "
        "<i>consolidate</i> /kənˈsɑlɪdeɪt/")
CLUE = ("Point out the clues that decide each gap: <i>can ___ attention</i> needs a verb (impair); "
        "<i>___ lack of sleep, night after night</i> needs an adjective meaning long-lasting (chronic).")

# 3 — lecture
PRE_Q = "Before you listen. What do you think happens in your brain while you sleep? Write two ideas."
NOTE_ORDER = ("The lecture follows the order of the rows below: first a definition, then two kinds of sleep, "
              "brain cleaning, sleep loss, teenagers, an example and the conclusion.")
PRONOUN = "she"
EX_ROW = ("Example:<br>Consolidation", "new memories → stable, long-term",
          "Jenkins &amp; Dallenbach, 1924: slept after learning → remembered more")
FRAME_ROWS = ["Deep (slow-wave) sleep", "REM sleep", "Brain cleaning", "Effects of sleep loss", "All-nighters",
              "Teenagers' body clock", "Example: Seattle start time", "Professor's conclusion"]
QS = [
    ("What is the lecture mainly about?",
     ["Why dreams are important for mental health",
      "How sleep supports memory, and what happens when we don't get enough",
      "The history of sleep research since 1924",
      "How to fall asleep faster before an exam"]),
    ("What did the 1924 study by Jenkins and Dallenbach show?",
     ["People remember more when they study at night.",
      "Dreams help people solve problems.",
      "People who slept after learning remembered more than people who stayed awake.",
      "Nonsense syllables are easier to remember than real words."]),
    ("According to the professor, when does most deep sleep happen?",
     ["In the first half of the night", "In the last hours of the night", "During afternoon naps",
      "Evenly throughout the night"]),
    ("Why does the professor mention an experiment with rats in a maze?",
     ["To show that rats need more sleep than humans",
      "To explain why animals dream",
      "To argue that animal research is unreliable",
      "To show that the brain replays experiences during sleep"]),
    ("What does the professor say REM sleep seems to help with?",
     ["Washing waste products out of the brain",
      "Connecting ideas and processing emotional experiences",
      "Moving information into the hippocampus",
      "Keeping the body warm at night"]),
    ("What can be inferred about a student who sleeps only from 1 a.m. to 5 a.m.?",
     ["They will miss a large share of their REM sleep.",
      "They will get no deep sleep at all.",
      "Their circadian rhythm will shift earlier.",
      "They will remember more than usual."]),
    ("What is the professor's attitude toward the research on the glymphatic system?",
     ["She thinks it proves that sleep cures brain disease.",
      "She believes most scientists have rejected it.",
      "She finds it promising but says there is still a lot to learn in humans.",
      "She considers it more important than memory consolidation."]),
    ('According to the professor, what is the "trap" of sleep loss?',
     ["Sleep loss makes people gain weight overnight.",
      "Tired people sleep too long the next night.",
      "Coffee stops working after one short night.",
      "Sleep-deprived people underestimate how impaired they are."]),
    ("According to the lecture, why do many teenagers fall asleep late?",
     ["They spend too much time on their phones.",
      "Melatonin is released later in the evening during adolescence.",
      "They need less sleep than adults.",
      "Schools give them too much homework."]),
    ("What happened after Seattle moved its high-school start time later?",
     ["Students went to bed later, so they got no extra sleep.",
      "Bus costs fell by half.",
      "Students slept about half an hour more, and their grades improved.",
      "California passed the same law that year."]),
]
KEY_3D = ["b", "c", "a", "d", "b", "a", "c", "d", "b", "c"]
WHY_3D = [
    ("Main idea", "a and d are not discussed; c is too narrow, since the 1924 study is only one early clue."),
    ("Detail", "The sleepers remembered more. Time of study (a), dreams (b) and the type of syllables (d) are not compared."),
    ("Detail", "Deep sleep happens mostly in the first half of the night; REM sleep (b) is concentrated late."),
    ("Purpose", "The same brain cells fired again while the rat slept, which shows replay; a, b and c are not mentioned."),
    ("Detail", "REM helps connect ideas and process emotions; waste removal (a) is the glymphatic system; c reverses "
               "the direction of storage."),
    ("Inference", "REM is concentrated in the last hours, so cutting the end of the night removes much of it. Deep "
                  "sleep comes early, so b is wrong."),
    ("Attitude", 'She calls it a recent discovery and says "we still have a lot to learn about it in humans"; a and '
                 "d are too strong, and b is not stated."),
    ("Detail", "Sleep-deprived people feel fine, so they keep doing it. a, b and c are not mentioned."),
    ("Detail", "She says it is biology, not laziness: melatonin is released later. Phones (a) and homework (d) are not "
               "mentioned, and teens need 8–10 hours, so c is wrong."),
    ("Detail", "Students slept about 30 minutes more and grades improved; a contradicts the study, b is not mentioned, "
               "and California's law came in 2019, three years later."),
]
MAIN_IDEA = ("Sleep plays an active role in memory: deep sleep and REM sleep consolidate and connect what we learn, "
             "so losing sleep, as many teenagers do, hurts learning.")
FRAME_KEY = [
    ["Deep (slow-wave) sleep", "Hippocampus replays the day", "Mostly 1st half of night; info → cortex; rats in a "
     "maze: same cells fire again"],
    ["REM sleep", "Connects ideas, processes emotions", "Last hours of night; sleepers more likely to find a hidden "
     "shortcut in a math problem"],
    ["Brain cleaning", "Fluid washes waste out during sleep", "2013, mice; glymphatic system; still a lot to learn "
     "in humans"],
    ["Effects of sleep loss", "Fast and underestimated", "1 short night → attention, reaction time ↓; chronic → "
     "mood, weight, immune system"],
    ["All-nighters", "Strategy backfires", "Lose the deep sleep that consolidates; arrive tired; extra study worth less"],
    ["Teenagers' body clock", "Circadian rhythm shifts later", "Melatonin later; can't sleep before ~11; need 8–10 "
     "hrs; 7:30 start → deprived"],
    ["Example: Seattle start time", "Later start → more sleep", "2016, 7:50 → 8:45; ~30 min more sleep; grades, "
     "attendance ↑; California law 2019"],
    ["Conclusion", "Sleep locks in learning", "Best thing after studying may be to go to bed"],
]

# 4 — school board panel
SPEAK_TITLE = "School board panel"
SUMMARY_COVER = ("what consolidation is, what deep sleep and REM sleep each do, why teenagers fall asleep late, and "
                 "the professor's conclusion.")
HOW_TITLE = "How the panel works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Speakers:</b> read your card and plan a 1-minute statement (4 min). <b>Board President:</b> plan your questions.",
    "Each speaker gives a 1-minute statement. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the Board President asks hard questions and speakers respond to each other.",
    "The Board President chooses ONE start time and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: The main reason we should start later is that <b>teenagers' body clocks shift "
            "later</b>. As a result, <b>an 8:45 start would give them about half an hour more sleep</b>.")
SITUATION = ("Your district's high schools start at 7:30 a.m., and teachers report that many students fall asleep "
             "in first period. The school board must decide today: keep 7:30, or move the start to 8:00 or 8:45.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Speaker", "Sleep scientist: move to 8:45",
     "teenagers' circadian rhythm shifts later; in Seattle, students slept about 30 minutes more and grades "
     "improved after a later start.",
     "results vary between schools, and some teenagers may simply stay up later."),
    ("Speaker", "Bus company manager: keep 7:30",
     "the same buses drive the high-school route first and the elementary route second; a later start means buying "
     "more buses and hiring more drivers.",
     "is saving money more important than students' health and grades?"),
    ("Speaker", "Working parent: keep 7:30 or 8:00",
     "many parents start work at 8:00 and drop their teenagers off on the way; younger children's schedules depend "
     "on the current times too.",
     "teenagers can travel on their own, and tired students are a safety risk on the roads."),
    ("Speaker", "Sports coach: no later than 8:00",
     "a later finish pushes practice into the evening; teams would miss class to travel to games, and students "
     "with jobs would finish work very late.",
     "athletes need sleep more than anyone, both to perform well and to avoid injuries."),
    ("Speaker", "Student representative: move to 8:45",
     "students are drowsy in first period and many drink energy drinks to stay alert; they would be healthier, "
     "happier and more focused.",
     "students may just use the extra time to stay up later on their phones."),
]
CHAIR = ("Chair", "Board President",
         "give each speaker 1 minute, then ask hard questions: Who pays for the change? Will students really sleep "
         "more? What happens to sports and family schedules?",
         "At the end, choose ONE start time and explain your decision in 30 seconds.")
USEFUL = ("The main reason is that… / As a result, … / This would lead to… / That's a fair point, but… / "
          "In the long run…")
STAGE4 = [
    'Panel set-up (3 min): groups of up to six. Read the five "How the panel works" steps and the example opening '
    "aloud. Hand out the role cards: five speakers (Sleep scientist, Bus company manager, Working parent, Sports "
    "coach, Student representative) and one Board President. With smaller groups, leave out the Sports coach first, "
    "then the Working parent.",
    "Prep (4 min): speakers read their card and prepare a 1-minute statement. The Board President prepares questions.",
    "Panel (8 min): each speaker gives a statement (1 min), then open discussion. The Board President must choose "
    "one start time and justify it in 30 seconds.",
    "Feedback (2 min): each Board President announces the decision and the deciding reason.",
]

# 5 — grammar
GRAM_TITLE = GRAM_SHORT = "Cause and effect"
DISC_PROMPT = "Discovery. Underline the words that link a cause to its effect."
DISC_EX = "Example: <b>Due to</b> stress, many people sleep badly."
DISCOVERY = [
    "This replay leads to stronger, more stable memories.",
    "Because REM sleep comes late in the night, cutting your sleep short by two hours removes a large share of it.",
    "Consequently, the extra hours of studying are often worth less than the sleep they replaced.",
    "Because of this mismatch, many teenagers are sleep-deprived all week.",
    "The effects come so fast that even one short night impairs attention and reaction time.",
    "Their late nights result from biology, not laziness.",
]
GT_HEAD = ["Cause → effect", "Effect ← cause, and intensity"]
GT_ROWS = [
    ["X <b>leads to</b> / <b>results in</b> + noun (Y)", "Y <b>results from</b> / <b>is caused by</b> + noun (X)"],
    ["<b>Because</b> + clause, …", "<b>because of</b> / <b>due to</b> + noun"],
    ["<b>As a result,</b> / <b>Consequently,</b> + new sentence", "<b>so</b> + adjective/adverb + <b>that</b> + clause"],
    ["…, <b>so</b> + clause", "<b>such</b> (a/an) + adjective + noun + <b>that</b> + clause"],
    ["…, <b>which means that</b> + clause", "X <b>is linked to</b> Y (a connection, not a proven cause)"],
]
PARTB_PROMPT = "Join each cause (→) and effect in one sentence. Use the words in brackets."
PARTB_EX = ("Example: I drank coffee at 9 p.m. → I couldn't sleep <i>(because)</i> → <b>Because I drank coffee at "
            "9 p.m., I couldn't sleep.</b>")
PARTB = [
    "blue light from screens → later bedtimes <i>(lead to)</i>",
    "the late bus → the students missed their first class <i>(because of)</i>",
    "the test was very difficult → nobody finished it <i>(so … that)</i>",
    "it was a very noisy night → I barely slept <i>(such … that)</i>",
    "chronic sleep loss → poor grades <i>(result from)</i>",
    "the school moved its start time to 8:45 → attendance improved <i>(Consequently)</i>",
]
BUILD_EX = "Example: leads to / sleep loss / poor focus → <b>Sleep loss leads to poor focus.</b>"
BUILD = [
    "so tired / was / that / Ana / she fell asleep in class",
    "results from / their late bedtime / biology, not laziness",
    "such / that / a long night / it was / I overslept",
    "can / impair / one short night / your memory",
    "is caused by / the shift / a change in melatonin",
]
KEY_5A = [
    "<i>leads to</i> (cause → effect, + noun)",
    "<i>Because</i> (+ clause)",
    "<i>Consequently</i> (starts a new sentence)",
    "<i>Because of</i> (+ noun)",
    "<i>so fast that</i> (so + adverb + that)",
    "<i>result from</i> (effect ← cause)",
]
KEY_5B = [
    "Blue light from screens can lead to later bedtimes.",
    "Because of the late bus, the students missed their first class. / The students missed their first class "
    "because of the late bus.",
    "The test was so difficult that nobody finished it.",
    "It was such a noisy night that I barely slept.",
    "Poor grades can result from chronic sleep loss.",
    "The school moved its start time to 8:45. Consequently, attendance improved.",
]
KEY_5C = [
    "Ana was so tired that she fell asleep in class.",
    "Their late bedtime results from biology, not laziness.",
    "It was such a long night that I overslept.",
    "One short night can impair your memory.",
    "The shift is caused by a change in melatonin.",
]
STAGE5 = [
    "Discovery (5 min): students underline the cause and effect language in the six lecture extracts in Part A.",
    "Concept check (3 min): write <i>sleep loss → poor memory</i> on the board and ask students to say it three ways: "
    "<i>Sleep loss leads to poor memory. / Poor memory can result from sleep loss. / Because of sleep loss, memory "
    "suffers.</i> Highlight what follows each linker: a noun (<i>because of, due to, lead to</i>) or a clause "
    "(<i>because, so, as a result</i>). Point out that <i>is linked to</i> shows a connection, not a proven cause.",
    "Controlled practice (7 min): pairs join the six causes and effects in Part B with the words in brackets.",
]

# 6 — academic discussion
PROF = ("Professor Lin",
        'Some universities have stopped scheduling classes before 10 a.m. and opened "nap rooms" on campus, '
        "arguing that well-rested students learn more. Critics say university students are adults who should "
        "manage their own time, and that the money would be better spent on other services. Should universities "
        "change their schedules and facilities to help students sleep more? Why or why not?")
POST1 = ("Hannah",
         "Yes. Most students are sleep-deprived, and research shows that tired students remember less. If the "
         "university's goal is learning, then protecting sleep is part of its job, just like keeping the library open.")
POST2 = ("Marco",
         "I'm not convinced. University students usually stay up late for social reasons, not because of early "
         "classes. Moving classes to 10 a.m. would just lead to later nights. Students need to learn self-discipline.")
MODEL_POST = (
    "Hannah and Marco both make reasonable points, but I think they overlook students who work. Many students have "
    "part-time jobs in the evening, so they finish late and still have to study afterward. For them, late nights "
    "don't result from poor self-discipline; they result from a schedule they can't control. Because of this, an "
    "8 a.m. class can leave them chronically sleep-deprived. Admittedly, some students would simply stay up later "
    "if classes started at 10, as Marco says. However, offering a later section of each required course would give "
    "working students a real choice. In my view, the goal should be flexibility rather than one rule for everyone, "
    "because a well-rested student is far more likely to retain what they learn."
)
MODEL_WHY = ("Why it scores well: a new idea (students who work) instead of simply choosing Hannah or Marco; four "
             "Worksheet 5 structures (<i>so, result from, Because of, because</i>); a concession "
             "(<i>Admittedly… However</i>); lesson terms (<i>chronically sleep-deprived, retain</i>).")

# 7 — homework
EMAIL = ("Your school is thinking about moving the start of classes from 7:30 to 8:45 next year. Write an email to "
         "the principal, Mr. Davis. In your email:",
         ["say whether you support the change",
          "describe how the current start time affects you or students you know",
          "suggest one way to solve a problem the change could cause"],
         "Mr. Davis, Principal")

# Teacher's Guide
TOPIC_ROW = "Sleep and memory: what does the brain do while we sleep, and should schools start later?"
GRAMMAR_ROW = ("Cause and effect: <i>lead to, result in, result from, because (of), due to, as a result, "
               "consequently, so… that, such… that</i>")
AIMS = ("By the end of the lesson, students can take structured notes on a 4-minute neuroscience lecture, summarize "
        "it in 60 seconds, use 10 topic words with correct collocations, link causes and effects with a range of "
        "structures, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the stress in <i>consolidation</i> /kənˌsɑlɪˈdeɪʃən/ and <i>circadian</i> /sərˈkeɪdiən/"
HW_SETUP = ("Elicit polite language for responding to a proposal (<i>I understand the reasons for…, but I would "
            "like to suggest…</i>) and one problem a later start could cause.")

# Scripts
LECTURE_TITLE = "Why We Sleep on It"
SPEAKER = "Professor (female), introductory neuroscience class."
LECTURE_START = "All right, let's get started."
SECOND_HALF = ("sleep loss and teenagers", "So what happens when we don't sleep enough?")
LECTURE = [
    "All right, let's get started. Hands up if you've ever stayed up all night before an exam. Quite a few of you. "
    "Today I'll try to convince you never to do that again. Our topic is what sleep does for memory.",
    "For a long time, scientists thought sleep was simply rest. We now know that's wrong. One of the earliest clues came in 1924, when two American psychologists, John Jenkins "
    "and Karl Dallenbach, asked volunteers to memorize lists of nonsense syllables. Some then went to sleep; others "
    "stayed awake. When they were tested later, the people who had slept remembered "
    "noticeably more. Sleep, it seems, protects new memories. Today we call this process consolidation: turning "
    "fragile new memories into stable, long-term ones.",
    "So how does it work? Sleep isn't one single state; it comes in cycles of about ninety minutes. Let's look at two "
    "kinds of sleep. The first is deep sleep, also called slow-wave sleep, which happens mostly in the first half of "
    "the night. During deep sleep, the hippocampus, a small structure that holds new information for the short term, "
    "replays the day's experiences. This replay leads to stronger, more stable memories. Information is gradually "
    "moved into the cortex for long-term storage. Researchers have even seen this in rats: the same pattern of brain "
    "cells that fired while a rat ran through a maze fired again while it slept.",
    "The second kind is REM sleep, short for rapid eye movement. It's when most vivid dreaming happens, and it's "
    "concentrated in the last hours of the night. REM sleep seems to help us connect ideas and process emotional "
    "experiences. In one well-known experiment, people who had slept were more than twice as likely to discover a "
    "hidden shortcut in a math problem as people who hadn't. Notice the consequence. Because REM sleep comes late in "
    "the night, cutting your sleep short by two hours removes a large share of it.",
    "There's a third job, a fairly recent discovery. In 2013, researchers studying mice found that during sleep, "
    "fluid flows through the brain much faster, washing away waste products that build up during the day. This "
    "so-called glymphatic system is far more active when we sleep. We still have a lot to learn about it in humans, but it suggests that sleep is, quite literally, the brain's "
    "cleaning time.",
    "So what happens when we don't sleep enough? The effects come so fast that even one short night impairs attention "
    "and reaction time. Chronic sleep loss, night "
    "after night, is linked to problems with mood, weight and the immune system. And here's the trap: people who are "
    "sleep-deprived consistently underestimate how impaired they are. They feel fine, so they keep doing it.",
    "Which brings me back to the all-nighter. Students stay up to study more, but the strategy backfires. You lose "
    "the deep sleep that would have consolidated what you studied, and you arrive at the exam tired. Consequently, "
    "the extra hours of studying are often worth less than the sleep they replaced.",
    "Now, teenagers have a special problem. Their late nights result from biology, not laziness. During adolescence, "
    "the circadian rhythm, the body's internal twenty-four-hour clock, shifts later. The hormone melatonin, which "
    "makes us feel sleepy, is released later in the evening, so many teenagers simply can't fall asleep before "
    "eleven. Yet most need eight to ten hours of sleep. If school starts at seven-thirty, the math doesn't work. "
    "Because of this mismatch, many teenagers are sleep-deprived all week.",
    "Some school districts have tested a solution. In 2016, Seattle moved its high-school start time from 7:50 to "
    "8:45. Researchers who followed students at two schools found that they slept about half an hour more per night, "
    "and their grades and attendance improved. In 2019, California went further and passed a law "
    "requiring most public high schools to start no earlier than 8:30.",
    "So, what's the takeaway? Sleep is not wasted time; it's when much of your learning actually gets locked in. If "
    "you want to remember what you study, the best thing you can do after studying may be to go to bed. For next "
    "class, keep a sleep diary for three nights: when you went to bed, when you woke up, and how alert you felt.",
]
SUMMARY_MODEL = (
    "The lecture was about how sleep helps memory. The professor explained consolidation, the process of turning "
    "fragile new memories into stable, long-term ones, and described a 1924 study in which people who slept after "
    "learning remembered more. During deep sleep, the hippocampus replays the day's experiences, which strengthens "
    "memories. REM sleep, which comes late in the night, helps us connect ideas and process emotions, and during "
    "sleep the brain also clears away waste. Sleep loss impairs attention quickly, so all-nighters usually backfire. "
    "Teenagers have a later circadian rhythm, and when Seattle moved its start time later, students slept more and "
    "their grades improved. She concluded that sleep is when learning gets locked in."
)
REPEAT = [
    "Sleep protects new memories.",
    "I felt drowsy all morning.",
    "Deep sleep happens early in the night.",
    "Most teenagers need eight to ten hours of sleep.",
    "Even one short night can impair attention and reaction time.",
    "Because REM sleep comes late, cutting your sleep short removes a large share of it.",
    "If you want to remember what you study, the best thing to do may be to go to bed.",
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
