"""Sleep and Memory — what does the brain do while we sleep? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Sleep_and_Memory_Student_Pack.pdf
  advanced/Sleep_and_Memory_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/sleep_and_memory.py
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
NOTES_EX = ("Introduction", "today's topic: what sleep does for <b>memory</b>")
NOTES = [
    ("The 1924 study", "volunteers memorized lists of @1 syllables"),
    ("Consolidation", "fragile new memories → stable, @2 ones"),
    ("Sleep cycles", "about @3 minutes each"),
    ("Deep sleep", "the @4 replays the day's experiences<br>information moved into the @5 for long-term storage"),
    ("REM sleep", "REM = rapid eye @6"),
    ("A third job", "2013 discovery in @7"),
    ("Not enough sleep", "one short night impairs attention and @8 time"),
    ("Teenagers", "most need @9 to ten hours of sleep"),
    ("Later start times", "2019, California: most public high schools start no earlier than @10"),
]
LISTEN_KEY = [
    ("nonsense", "asked volunteers to memorize lists of nonsense syllables"),
    ("long-term", "turning fragile new memories into stable, long-term ones"),
    ("90 / ninety", "it comes in cycles of about ninety minutes"),
    ("hippocampus", "the hippocampus… replays the day's experiences"),
    ("cortex", "information is gradually moved into the cortex for long-term storage"),
    ("movement", "REM sleep, short for rapid eye movement"),
    ("mice", "in 2013, researchers studying mice found…"),
    ("reaction", "even one short night impairs attention and reaction time"),
    ("8 / eight", "most need eight to ten hours of sleep"),
    ("8:30", "requiring most public high schools to start no earlier than 8:30"),
]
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

# 4 — school board panel
SPEAK_TITLE = "School board panel"
SUMMARY_COVER = ("what consolidation is, what deep sleep and REM sleep each do, why teenagers fall asleep late, and "
                 "the professor's conclusion.")
HOW_TITLE = "How the panel works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Speakers:</b> read your card and plan a 1-minute statement (2 min). <b>Board President:</b> plan your questions.",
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
    'Panel set-up (2 min): groups of up to six. Read the five "How the panel works" steps and the example opening '
    "aloud. Hand out the role cards: five speakers (Sleep scientist, Bus company manager, Working parent, Sports "
    "coach, Student representative) and one Board President. With smaller groups, leave out the Sports coach first, "
    "then the Working parent.",
    "Prep (2 min): speakers read their card and prepare a 1-minute statement. The Board President prepares questions.",
    "Panel (7 min): each speaker gives a statement (1 min), then open discussion. The Board President must choose "
    "one start time and justify it in 30 seconds.",
    "Feedback (1 min): each Board President announces the decision and the deciding reason.",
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
             "Worksheet 6 structures (<i>so, result from, Because of, because</i>); a concession "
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
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute neuroscience lecture, summarize "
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

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why):
    return {"q": q, "a": a, "p": p, "quote": quote, "why": why}


READ_TITLE = "The Night Shift of the Mind"
READ_SUB = "A century of experiments on sleep and memory"
READ = [
    ("A", "For most of history, sleep was seen as a period when the brain simply switched off. The first serious "
          "challenge to that view came in 1924, when two American psychologists, John Jenkins and Karl Dallenbach, "
          "asked two students to learn lists of nonsense syllables and then tested them after different periods of "
          "either sleep or ordinary daytime activity. The students remembered considerably more after sleeping. "
          "Jenkins and Dallenbach concluded that forgetting is not just a matter of time passing; it depends on what "
          "we do in the meantime, and the events of a waking day seem to interfere with what we have just learned." " Their study was very small, but its central finding has been confirmed many times since."),
    ("B", "The next breakthrough was accidental. In 1953, Eugene Aserinsky, a graduate student at the University of "
          "Chicago, attached electrodes to his eight-year-old son's face during a night in the laboratory and noticed "
          "bursts of rapid eye movements. Working with his supervisor, Nathaniel Kleitman, he showed that these "
          "periods returned several times a night and were closely linked to dreaming. The discovery of REM sleep "
          "proved that the sleeping brain goes through regular cycles and is, at times, almost as active as it is "
          "during the day." " Before this, scientists had assumed that sleep was a single, uniform state from the moment we close "
          "our eyes until we wake up."),
    ("C", "Other researchers wanted to know what happens when sleep is removed altogether. In 1964, a seventeen-year-old "
          "high school student named Randy Gardner stayed awake for about eleven days as part of a science fair "
          "project, watched by a sleep researcher from Stanford University. As the days went by, he developed "
          "problems with concentration and short-term memory, and at one point he became confused about who he was. "
          "Such experiments are now considered unsafe, and records of this kind are no longer officially recognized." " After he finally slept for about fourteen hours, he appeared to recover fully, which led some "
          "people to underestimate the risks of sleep loss."),
    ("D", "Modern studies follow a more careful design. Volunteers usually learn something in the evening, such as "
          "pairs of words or a sequence of finger movements on a keyboard. Half of them then sleep in the laboratory "
          "while their brain activity is recorded; the other half stay awake. Both groups are tested later, often "
          "after a further night of normal sleep so that tiredness does not affect the results. When the scores are "
          "compared, the sleep group typically performs better, and the size of their improvement can be linked to "
          "particular stages of sleep." " The second night matters: without it, the group that stayed awake would be exhausted, and any "
          "difference might simply reflect tiredness."),
    ("E", "Researchers such as Jan Born in Germany have tried to go further and change memory during sleep itself. In "
          "one well-known experiment, volunteers learned the locations of pairs of cards while a rose scent was "
          "released into the room. When the same scent was released again during their deep sleep, they remembered "
          "the card locations better the next day. Similar results have been reported with sounds. The findings "
          "suggest that sleep does not just protect memories but actively strengthens them." " The scent seems to act as a reminder, prompting the brain to replay the new memories without the "
          "volunteers being aware of it."),
    ("F", "Not every claim has survived. In the 1950s and 1960s, companies sold devices that promised to teach "
          "languages through recordings played during sleep. When scientists checked that people were truly asleep, "
          "almost nothing new was learned. The lesson of a century of research is therefore a modest one: sleep "
          "cannot replace study, but it appears to be the time when the brain decides what is worth keeping." " Today, researchers are more interested in protecting sleep than in using it to learn new material."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("Jenkins and Dallenbach tested their students after periods of sleep and of waking activity.", "TRUE"),
     "items": [
         I("Jenkins and Dallenbach believed that forgetting is caused only by the passing of time.", "FALSE", "A",
           "forgetting is not just a matter of time passing",
           "They said the opposite: what we do in the meantime also matters."),
         I("Aserinsky's son later became a sleep researcher himself.", "NOT GIVEN", "B",
           "attached electrodes to his eight-year-old son's face",
           "The son is mentioned only as the subject of the night in the lab; nothing about his career."),
         I("During REM sleep, the brain can be nearly as active as when a person is awake.", "TRUE", "B",
           "almost as active as it is during the day",
           "<i>Almost as active</i> = <i>nearly as active</i>."),
         I("Records for staying awake, like Randy Gardner's, are still officially recognized today.", "FALSE", "C",
           "records of this kind are no longer officially recognized",
           "The passage says they are <i>no longer</i> recognized."),
         I("The rose-scent experiment has been repeated successfully in several other countries.", "NOT GIVEN", "E",
           "Similar results have been reported with sounds",
           "Other studies used sounds, but the passage says nothing about repeating the scent study elsewhere."),
     ]},
    {"type": "features",
     "people": [("A", "John Jenkins and Karl Dallenbach"), ("B", "Eugene Aserinsky"), ("C", "Randy Gardner"),
                ("D", "Jan Born")],
     "ex": ("noticed unusual eye activity while observing a family member", "B"),
     "items": [
         I("found that people remember more after sleeping than after normal daytime activity", "A", "A",
           "The students remembered considerably more after sleeping",
           "D (Born) also found better memory, but by adding a scent during sleep, not by comparing sleep with waking."),
         I("showed that a smell could be used to influence memory during sleep", "D", "E",
           "When the same scent was released again during their deep sleep",
           "Only Born's team used a scent. Aserinsky (B) recorded eye movements."),
         I("had difficulty concentrating after a long period without sleep", "C", "C",
           "he developed problems with concentration and short-term memory",
           "Gardner was the subject, not a researcher; nobody else in the passage went without sleep."),
         I("helped to show that sleep happens in repeated cycles", "B", "B",
           "these periods returned several times a night",
           "Jenkins and Dallenbach (A) studied memory, not the structure of sleep."),
     ]},
    {"type": "flow", "title": "A typical sleep-and-memory experiment",
     "steps": ["Volunteers learn {0} of words or a sequence of finger movements in the evening.",
               "One group sleeps in the laboratory while its {1} is recorded; the other group stays awake.",
               "Both groups often have a further night of {2} sleep before the test.",
               "The scores of the two groups are {3}.",
               "The size of the improvement is linked to particular {4} of sleep."],
     "ex": "pairs",
     "items": [
         I("", "brain activity", "D", "while their brain activity is recorded",
           "<i>Activity</i> or <i>brain</i> alone is incomplete; the passage records brain activity."),
         I("", "normal", "D", "after a further night of normal sleep",
           "<i>Sleep</i> is already printed after the gap; the missing word describes the night."),
         I("", "compared", "D", "When the scores are compared",
           "<i>Tested</i> happens before the comparison and does not complete the step."),
         I("", "stages", "D", "linked to particular stages of sleep",
           "<i>Stages of sleep</i> repeats <i>of sleep</i>, which is already printed after the gap."),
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
COVER = {'about': "We spend roughly a third of our lives asleep, yet for most of history sleep was seen as simply time when the brain was switched off. Scientists now know that the sleeping brain is busy: it sorts the day's experiences, strengthens some memories and lets others fade. That makes sleep especially important for students. In this lesson you will look at how sleep helps us learn, what happens when we do not get enough, and whether school schedules should change.", 'facts': [('Half asleep', 'Dolphins sleep with one half of the brain at a time, so they can keep swimming and come up to breathe.', 'Studies of unihemispheric sleep in dolphins; widely reported by marine research institutes.'),
    ('Champion sleepers', 'The little brown bat sleeps about 20 hours a day, one of the longest sleep times recorded in mammals.', 'Comparative studies of mammal sleep (about 19.9 hours a day).'),
    ('Tired like tipsy', 'After 17–19 hours without sleep, people performed some tests about as badly as people with a blood alcohol level of 0.05%.', 'Williamson and Feyer, Occupational and Environmental Medicine, 2000.'),
    ('A prize for flies', 'The 2017 Nobel Prize in medicine went to three scientists who discovered genes that control the body clock, by studying fruit flies.', 'Nobel Prize in Physiology or Medicine 2017: Hall, Rosbash and Young.')], 'words': [('hippocampus', 'n.', '/ˌhɪp.əˈkæm.pəs/', 'the part of the brain that helps form new memories', 'Damage to the hippocampus can make it hard to remember new things.'),
    ('melatonin', 'n.', '/ˌmel.əˈtoʊ.nɪn/', 'a hormone that makes us feel sleepy when it gets dark', 'Bright screens at night can delay the release of melatonin.'),
    ('electrode', 'n.', '/ɪˈlek.troʊd/', 'a small piece of metal that picks up or sends electrical signals', 'The doctor attached electrodes to her chest to check her heart.'),
    ('syllable', 'n.', '/ˈsɪl.ə.bəl/', 'a part of a word with one vowel sound', '“Memory” has three syllables.'),
    ('all-nighter', 'n.', '/ˌɑːl ˈnaɪ.t̬ɚ/', 'a whole night spent awake, usually studying or working', 'She pulled an all-nighter before the exam.'),
    ('backfire', 'v.', '/ˌbækˈfaɪr/', 'to have the opposite result to the one you wanted', 'His plan to save time backfired.'),
    ('adolescence', 'n.', '/ˌæd.əlˈes.əns/', 'the period between being a child and an adult', 'Many sleep habits change during adolescence.'),
    ('cortex', 'n.', '/ˈkɔːr.teks/', 'the outer layer of the brain, used for thinking', 'The cortex helps us plan and solve problems.')], 'think': ['How many hours do you usually sleep on a school or work night? Is it enough?', 'Have you ever studied all night before a test? How did it go?']}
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
