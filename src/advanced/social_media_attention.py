"""Social Media and Attention — are apps designed to capture our attention? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Social_Media_Attention_Student_Pack.pdf
  advanced/Social_Media_Attention_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/social_media_attention.py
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

SLUG = "Social_Media_Attention"
TOPIC = "Social Media &amp; Attention"
FOOT_TOPIC = "Social Media & Attention"
GUIDE_KIND = "Guide"  # full "Teacher's Guide" is too long for one line with this title
LEDE = "Advanced TOEFL lesson — are apps designed to capture our attention, and what does that do to our focus?"

INTERVIEW = [
    "How many hours a day do you think you spend on your phone? Is that more or less than you'd like?",
    "Which app do you use most? Why do you find it useful or enjoyable?",
    "Some schools ban phones during the school day. Do you think this is a good idea? Why?",
    "Describe a time when your phone distracted you at an important moment.",
    "Does social media bring people closer together or push them apart? Why?",
]
SHORT_QS = "1, 3 and 5"

VOCAB = [
    ("distraction", "c"), ("compulsive", "h"), ("notification", "a"), ("concentrate", "f"), ("multitask", "j"),
    ("addictive", "e"), ("engagement", "b"), ("productivity", "i"), ("screen time", "d"), ("deliberately", "g"),
]
DEFS = {
    "a": "a message on a phone or computer that tells you something new has happened",
    "b": "how much people interact with a post, an app or a product",
    "c": "something that takes your attention away from what you are doing",
    "d": "the time a person spends looking at phones, computers or TVs",
    "e": "making you want to do or use something more and more",
    "f": "to give all your attention to something",
    "g": "on purpose, with a clear intention",
    "h": "difficult to stop or control",
    "i": "how much work you get done in a certain time",
    "j": "to do several things at the same time",
}
EX0 = ("scroll", "to move text or images up or down on a screen")
BOX = ["distraction", "compulsive", "notification", "concentrate", "multitask", "addictive", "engagement",
       "productivity", "screen time", "deliberately"]
STRUCK = "screen time"
EX2B = "Example: Many parents try to limit their children's <b>screen time</b> on school nights."
PARA = (
    "Many apps are {1} designed to keep us using them for as long as possible. Every {2}, with its sound and red dot, "
    "pulls our attention back to the phone. Companies measure success through {3}: likes, comments, shares and "
    "minutes spent on the app. Some people find social media so {4} that they open it hundreds of times a day, and "
    "their checking becomes {5}: they reach for the phone without even deciding to. Students often believe they can "
    "{6}, chatting with friends while doing homework, but research shows that each {7} makes it harder to {8} on the "
    "main task. In the workplace, constant interruptions can seriously reduce {9}."
)
PARA_KEY = ["deliberately", "notification", "engagement", "addictive", "compulsive", "multitask", "distraction",
            "concentrate", "productivity"]
KEY2B_WHY = ("4 vs 5: <i>addictive</i> describes the thing that hooks you (social media); <i>compulsive</i> describes "
             "behavior you can't control (checking). 8: <i>concentrate on</i> + task.")
PRON = ("<i>compulsive</i> /kəmˈpʌlsɪv/, <i>deliberately</i> /dɪˈlɪbərətli/, <i>productivity</i> "
        "/ˌproʊdʌkˈtɪvəti/, <i>multitask</i> /ˌmʌltiˈtæsk/")
CLUE = ("Point out the clues that decide each gap: <i>Every ___, with its sound and red dot</i> needs a noun "
        "(notification); <i>Many apps are ___ designed</i> needs an adverb (deliberately).")

PRE_Q = "Before you listen. How do phones and apps affect our ability to concentrate? Write two ideas."
NOTES_EX = ("The attention economy", "apps compete for one limited <b>resource</b>: our attention")
NOTES = [
    ("Shorter attention?", "how long people focus on a single @1 before switching"),
    ("Design 1: notifications", "sounds, vibrations and red @2"),
    ("Design 2: infinite scrolling", "the @3 never ends, so there's no natural moment to stop"),
    ("The 2017 phone study", "tests of memory and @4<br>phones on the desk, in a pocket or bag, or in another @5"),
    ("Teenagers", "almost @6 of American teens are online almost constantly<br>nearly double the figure from @7"),
    ("Governments", "phone restrictions in schools have risen @8 in the last few years<br>"
     "end of 2024: around @9 % of education systems had some kind of ban"),
    ("Conclusion", "protecting focus = e.g. turning off @10"),
]
LISTEN_KEY = [
    ("screen", "how long people focus on a single screen before switching"),
    ("dots", "notifications use sounds, vibrations and red dots"),
    ("feed", "the feed never ends"),
    ("reasoning", "tests of memory and reasoning"),
    ("room", "others in another room"),
    ("half", "almost half of American teenagers now say they are online almost constantly"),
    ("2015", "nearly double the figure from 2015"),
    ("sharply", "has risen sharply in the last few years"),
    ("40 / forty", "around forty percent of education systems worldwide had some kind of ban"),
    ("notifications", "turning off notifications"),
]
QS = [
    ("What is the lecture mainly about?",
     ["How to design a successful app",
      "How apps compete for our attention and how this affects us",
      "The history of the smartphone",
      "Why goldfish have short memories"]),
    ("Why do social media companies compete for attention, according to the professor?",
     ["More time on the app means more advertising money.",
      "They are required to by law.",
      "Users pay for each minute they spend.",
      "Attention helps them design better phones."]),
    ("According to Gloria Mark's recent research, how long do people focus on one screen, on average?",
     ["About two and a half minutes", "About seventy-five seconds", "About forty-seven seconds",
      "About twenty minutes"]),
    ("What does the professor say about the goldfish claim?",
     ["It has no scientific basis.", "It was proven in 2015.", "It applies only to teenagers.",
      "It explains Gloria Mark's results."]),
    ("According to the professor, what is the cost of switching tasks?",
     ["It damages the phone's battery.",
      "It can take more than twenty minutes to return fully to the original task.",
      "It makes notifications louder.",
      "It improves creativity."]),
    ("Why does the professor compare infinite scrolling to slot machines?",
     ["To show that social media is illegal",
      "To explain how apps make money from gambling",
      "To argue that adults use phones more than teenagers",
      "To show that unpredictable rewards keep people checking"]),
    ("Why did the professor ask the students to put their phones in their bags?",
     ["A phone nearby can reduce mental performance.",
      "Phones were not allowed in the building.",
      "She wanted to collect them later.",
      "They were making noise."]),
    ("In the 2017 study, what happened to scores as the phone was moved further away?",
     ["They fell sharply.", "They stayed the same.", "They rose steadily.", "They rose and then fell."]),
    ("What is the professor's view of the research on teenagers' well-being?",
     ["It proves that social media causes anxiety.",
      "It shows that social media has no effect.",
      "It applies only to American teenagers.",
      "The evidence is mixed, and the effect varies between individuals."]),
    ("What did Australia do in 2024?",
     ["It banned phones in all workplaces.",
      "It passed a law banning social media accounts for children under sixteen.",
      "It required apps to remove notifications.",
      "It made infinite scrolling illegal."]),
]
KEY_3D = ["b", "a", "c", "a", "b", "d", "a", "c", "d", "b"]
WHY_3D = [
    ("Main idea", "a, c and d are not the topic; the goldfish is a myth she mentions in passing."),
    ("Detail", "The apps are free, so more time means more ads seen."),
    ("Detail", "2.5 min (2004) → 75 s (2012) → about 47 s in recent studies."),
    ("Detail", '"That claim, by the way, has no scientific basis."'),
    ("Detail", "After an interruption, it can take more than 20 minutes to return fully."),
    ("Purpose", "Unpredictable (variable) rewards keep us checking, like slot machines."),
    ("Inference", "In the 2017 study, simply having a phone nearby lowered scores."),
    ("Detail", "Scores rose steadily from desk to pocket or bag to another room."),
    ("Attitude", '"The evidence is mixed… it varies considerably from person to person."'),
    ("Detail", "A ban on social media accounts for children under 16."),
]
MAIN_IDEA = ("Apps are deliberately designed to capture our attention, which is shrinking on screens and costly to "
             "switch, so protecting our focus now takes deliberate effort.")

SPEAK_TITLE = "Family screen-rules meeting"
SUMMARY_COVER = ("what the attention economy is, how attention on screens has changed, two design features, the "
                 "phone-nearby study, and the professor's conclusion.")
HOW_TITLE = "How the family meeting works"
HOW_STEPS = [
    "Read the situation and the screen-time figures below. Your teacher gives you ONE card.",
    "<b>Family members:</b> read your card and plan a 1-minute statement (2 min). <b>Counselor:</b> plan your questions.",
    "Each family member speaks for 1 minute. Use the figures, and answer the criticism before anyone else says it.",
    "Open discussion: the Counselor asks hard questions and family members respond to each other.",
    "The Counselor chooses ONE house rule and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: Lia's screen time is <b>twice as high as</b> Mom's, and her grades have <b>dropped "
            "slightly</b> this year. That's why we need a clear rule.")
SITUATION = ("The Silva family is arguing about phones. Their weekly phone reports show this average daily screen "
             "time: <b>Mom 3.5 h, Dad 4 h, Lia (15) 7 h, Theo (10) 2.5 h.</b> Lia's grades have dropped slightly this "
             "year. Tonight, the family must agree on ONE new house rule.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Family member", "Mom: no phones in bedrooms at night",
     "screens before bed hurt sleep; a charging station in the kitchen helps everyone, adults included.",
     "you use your phone as an alarm and check work emails late at night."),
    ("Family member", "Dad: no phones at the dinner table",
     "dinner is the only time the family is together, and the rule is simple and easy to check.",
     "you have the second-highest screen time and often watch the news at the table."),
    ("Family member", "Lia (15): no rules, just trust",
     "most of your screen time is chatting with friends and watching study videos; rules feel like punishment.",
     "seven hours a day is twice Mom's figure, and your grades have dropped."),
    ("Family member", "Theo (10): one daily limit for all",
     "a fair limit, like three hours a day, should apply to the adults too, not just to the kids.",
     "the adults need screens for work, so one limit for everyone isn't realistic."),
    ("Family member", "Grandma: a phone-free weekend afternoon",
     "one screen-free afternoon a week for games, walks or cooking together builds better habits.",
     "it doesn't change the daily pattern, and the kids may just catch up later."),
]
CHAIR = ("Chair", "Family Counselor",
         "give each family member 1 minute, then ask hard questions: Is the rule fair to everyone? How will you check "
         "it? What happens if someone breaks it?",
         "At the end, choose ONE house rule and explain your decision in 30 seconds.")
USEFUL = ("The figures show that… / …is twice as high as… / …has risen / dropped… / I see your point, but… / "
          "What if we tried…?")
STAGE4 = [
    'Meeting set-up (2 min): groups of up to six. Read the situation and the five "How the family meeting works" steps '
    "aloud, then check the figures with two quick questions (Who has the most screen time? How much more than Theo?). "
    "Hand out the role cards: five family members (Mom, Dad, Lia, Theo, Grandma) and one Family Counselor. With "
    "smaller groups, leave out Grandma first, then Theo.",
    "Prep (2 min): family members read their card and prepare a 1-minute statement. The Counselor prepares questions.",
    "Meeting (7 min): each family member speaks (1 min), then open discussion. The Counselor must choose one house "
    "rule and justify it in 30 seconds.",
    "Feedback (1 min): each Counselor announces the rule and the deciding reason.",
]

GRAM_TITLE = "Describing data and trends"
GRAM_SHORT = "Data and trends"
DISC_PROMPT = "Discovery. Underline the words that describe numbers, changes and trends."
DISC_EX = "Example: Screen time <b>increased sharply</b> during the pandemic."
DISCOVERY = [
    "The average time fell from about two and a half minutes in 2004 to around seventy-five seconds in 2012.",
    "In recent studies, it has dropped even further, to roughly forty-seven seconds.",
    "Almost half of American teenagers now say they are online almost constantly, nearly double the figure from 2015.",
    "Scores rose steadily as the phone was moved further away.",
    "The effect on well-being is small on average, but it varies considerably from person to person.",
    "The number of countries restricting phones in schools has risen sharply in the last few years.",
]
GT_HEAD = ["Language", "Examples"]
GT_ROWS = [
    ["Verbs of change", "<b>rise / increase / grow</b>; <b>fall / drop / decline</b>; <b>peak</b>; <b>remain stable</b>"],
    ["Nouns of change", "a <b>rise in</b> use; a <b>drop of</b> 20%; a <b>decline in</b> scores"],
    ["How much and how fast", "<b>sharply, dramatically, steadily, gradually, slightly</b>"],
    ["Numbers", "<b>from</b> 75 <b>to</b> 47 seconds; rose <b>by</b> 1.6 hours; <b>roughly / nearly</b> double"],
    ["Comparing", "<b>twice as much</b> … <b>as</b>; <b>almost half</b> of; <b>the highest</b> level"],
]
PARTB_DATA = tbl(["Teens in Country X", "2015", "2018", "2021", "2024"],
                 [["Hours per day on social media", "2.0", "2.9", "3.6", "3.5"]],
                 cls="compact", widths=["44%", "14%", "14%", "14%", "14%"])
PARTB_LINES = False  # answers go in the gaps
PARTB_PROMPT = "Look at the data and complete each sentence with one or two words."
PARTB_EX = "Example: Between 2015 and 2018, use went up <b>by</b> 0.9 hours."
PARTB = [
    "Teen social media use ______ steadily between 2015 and 2021.",
    "It went up ______ 2.0 hours ______ 3.6 hours.",
    "Use ______ in 2021 and then fell slightly.",
    "Between 2021 and 2024, there was a ______ drop of 0.1 hours.",
    "In 2024, teens spent ______ twice as much time on social media as in 2015.",
    "There was a sharp ______ in use between 2015 and 2018.",
]
BUILD_EX = "Example: dropped / the number / slightly / in 2024 → <b>The number dropped slightly in 2024.</b>"
BUILD = [
    "rose / use / sharply / after 2015",
    "a steady / there was / in screen time / increase",
    "fell / from / attention spans / 75 to 47 seconds",
    "has / the figure / nearly doubled / since 2015",
    "remained / scores / stable / after 2022",
]
KEY_5A = [
    "<i>fell from… to…</i>",
    "<i>has dropped even further, to roughly…</i>",
    "<i>Almost half</i>; <i>nearly double the figure</i>",
    "<i>rose steadily</i>",
    "<i>small on average</i>; <i>varies considerably</i>",
    "<i>has risen sharply</i>",
]
KEY_5B = [
    "rose / increased / grew",
    "from … to",
    "peaked",
    "slight / small",
    "almost / nearly",
    "rise / increase",
]
KEY_5C = [
    "Use rose sharply after 2015.",
    "There was a steady increase in screen time.",
    "Attention spans fell from 75 to 47 seconds.",
    "The figure has nearly doubled since 2015.",
    "Scores remained stable after 2022.",
]
STAGE5 = [
    "Discovery (5 min): students underline the language of numbers and trends in the six lecture extracts in Part A.",
    "Concept check (3 min): draw a quick line graph on the board and elicit verbs (<i>rise, fall, peak, remain "
    "stable</i>) and adverbs (<i>sharply, steadily, slightly</i>). Contrast <i>rose <b>by</b> 1.6 hours</i> (the "
    "amount of change) with <i>rose <b>to</b> 3.6 hours</i> (the final level), and verb + adverb (<i>rose "
    "sharply</i>) with adjective + noun (<i>a sharp rise</i>).",
    "Controlled practice (7 min): pairs read the data table and complete the six sentences in Part B.",
]

PROF = ("Professor Bauer",
        "Several countries, including Brazil, now restrict phones in schools, and Australia has banned social media "
        "accounts for children under sixteen. Supporters say these laws protect children's attention and mental "
        "health. Critics say they are hard to enforce and that young people need to learn to manage technology "
        "themselves. Should governments set age limits for social media? Why or why not?")
POST1 = ("Laura",
         "Yes. Apps are designed by experts to be as addictive as possible, so it isn't a fair fight for a "
         "twelve-year-old. We already have age limits for driving and alcohol, so why not for social media?")
POST2 = ("Samir",
         "I disagree. Teenagers will just lie about their age or use their parents' accounts. It would be far more "
         "effective to teach students how these apps work and how to control their own screen time.")
MODEL_POST = (
    "Laura and Samir both make strong points, but I think the debate focuses too much on teenagers and too little on "
    "the apps. The time teens spend online has risen sharply over the last decade, nearly doubling in some surveys, "
    "and this is not an accident. Features like infinite scrolling and constant notifications are deliberately "
    "designed to keep users engaged. So instead of only banning young users, governments should require apps to "
    "switch off these features by default for anyone under eighteen. Admittedly, as Samir says, age limits are "
    "difficult to enforce. However, design rules would apply to every account, making the apps less addictive for "
    "everyone, adults included. In the long run, that would protect attention far more effectively than age checks "
    "alone."
)
MODEL_WHY = ("Why it scores well: a new idea (regulate the design of apps, not only users' age) instead of simply "
             "choosing Laura or Samir; trend language (<i>has risen sharply, over the last decade, nearly "
             "doubling</i>); a concession (<i>Admittedly… However</i>); lesson terms (<i>deliberately, notifications, "
             "addictive</i>).")

EMAIL = ("Your school plans to ban phones completely, including during breaks and lunch, from next semester. Write an "
         "email to the principal, Ms. Harris. In your email:",
         ["say whether you agree with the plan",
          "describe how students use their phones during breaks",
          "suggest a compromise that would protect students' attention"],
         "Ms. Harris, Principal")

TOPIC_ROW = ("Social media and attention: are apps designed to capture our attention, and what does that do to our "
             "focus?")
GRAMMAR_ROW = ("Describing data and trends: <i>rise / fall / peak / remain stable; sharply, steadily, slightly; from… "
               "to…, by…; nearly double, twice as much</i>")
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute psychology and media lecture, "
        "summarize it in 60 seconds, use 10 topic words with correct collocations, describe numbers and trends "
        "accurately, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = "Optional: sketch a simple line graph on the board for the Stage 6 concept check."
REPEAT_WATCH = "the numbers (<i>forty-seven</i>, <i>twenty twelve</i>) and the stress in <i>notification</i>"
HW_SETUP = ("Elicit language for proposing a compromise (<i>Would it be possible to…? Perhaps phones could be "
            "allowed…</i>) and one argument on each side.")

LECTURE_TITLE = "The Battle for Your Attention"
SPEAKER = "Professor (female), introductory psychology and media class."
LECTURE_START = "Okay, let's begin."
SECOND_HALF = ("the phone study, teenagers and responses", "Now, why did I ask you to put your phones away?")
LECTURE = [
    "Okay, let's begin. Please put your phones face down on the desk. Actually, let's put them in your bags; I'll "
    "explain why later. Today's topic is the attention economy. Most social media apps are free, so how do they make "
    "money? By selling advertising. And the more time we spend on an app, the more ads we see. In other words, these "
    "companies compete for one limited resource: our attention.",
    "Is our attention really getting shorter? The psychologist Gloria Mark has measured how long people focus on a "
    "single screen before switching to something else. The average time fell from about two and a half minutes in "
    "2004 to around seventy-five seconds in 2012. In recent studies, it has dropped even further, to roughly "
    "forty-seven seconds. You may also have heard that humans now have a shorter attention span than a goldfish. That "
    "claim, by the way, has no scientific basis.",
    "Why does switching matter? Because every switch has a cost. Mark's research suggests that after an "
    "interruption, it can take more than twenty minutes, on average, to return fully to the original task. If you "
    "check your phone every few minutes while writing an essay, you may never reach deep concentration at all.",
    "Some of this distraction is deliberately designed. Notifications use sounds, vibrations and red dots to pull us "
    "back to the app, and many apps send them at the moments when we're most likely to respond.",
    "Then there's infinite scrolling. The feed never ends, so there's no natural moment to stop. And the content is "
    "unpredictable: sometimes boring, sometimes exciting. Psychologists call this a variable reward, and it's the same "
    "principle that keeps people playing slot machines. We keep checking because the next post might be the good one.",
    "Now, why did I ask you to put your phones away? In a 2017 study, researchers asked students to complete tests "
    "of memory and reasoning. Some left their phones on the desk, face down and silent; others left them in a pocket "
    "or bag, and others in another room. Scores rose steadily as the phone was moved further away. Simply having a "
    "phone nearby seems to use up some of our mental capacity, even when we're not using it.",
    "What about teenagers? Here's a striking figure from the Pew Research Center. Almost half of American teenagers "
    "now say they are online almost constantly, nearly double the figure from 2015. Many researchers link heavy "
    "social media use to anxiety and poor sleep, but I should be careful here: the evidence is mixed. The effect on "
    "well-being is small on average, but it varies considerably from person to person.",
    "Governments are responding. The number of countries restricting phones in schools has risen sharply in the last "
    "few years. By the end of 2024, around forty percent of education systems worldwide had some kind of ban, and "
    "Brazil introduced national restrictions in 2025. Australia went further, passing a law in 2024 that bans social "
    "media accounts for children under sixteen.",
    "So, what's my conclusion? Our attention isn't simply getting weaker; it's being competed for by some of the most "
    "sophisticated technology ever designed. That doesn't mean phones are evil. But it does mean that protecting our "
    "focus takes deliberate effort: turning off notifications, keeping the phone in another room while we study, and "
    "noticing when checking becomes compulsive.",
]
SUMMARY_MODEL = (
    "The lecture was about the attention economy: social media apps are free, so they compete for our attention to "
    "sell advertising. Gloria Mark found that the time people focus on one screen fell from about two and a half "
    "minutes in 2004 to around forty-seven seconds in recent studies, and returning to a task after an interruption "
    "can take more than twenty minutes. Apps are deliberately designed to keep us checking, with notifications and "
    "infinite scrolling that work like slot machines. A 2017 study showed that even having a phone nearby lowers test "
    "scores. Almost half of American teenagers say they're online almost constantly, although the evidence on "
    "well-being is mixed. She concluded that protecting our focus takes deliberate effort."
)
REPEAT = [
    "Attention is a limited resource.",
    "Notifications pull us back to the app.",
    "The feed never ends.",
    "Every switch between tasks has a cost.",
    "Scores rose steadily as the phone was moved further away.",
    "The average time fell from two and a half minutes to around forty-seven seconds.",
    "Protecting our focus takes deliberate effort, like keeping the phone in another room.",
]

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why):
    return {"q": q, "a": a, "p": p, "quote": quote, "why": why}


READ_TITLE = "Old Fears, New Screens"
READ_SUB = "A short history of worries about distraction"
READ = [
    ("A", "Concern that a new technology will ruin our ability to think is not new. In Plato's dialogue "
          "<i>Phaedrus</i>, written in the fourth century BCE, Socrates tells a story in which an Egyptian king "
          "warns that the invention of writing will weaken memory, because people will rely on marks on a page "
          "instead of their own minds." " Writing, he says, offers a reminder, not real memory. They will seem to know a great deal, the king argues, while actually "
          "understanding very little. Ironically, we know about this argument only because Plato wrote it down."),
    ("B", "Similar worries followed the spread of print. In the late eighteenth century, critics in Germany and "
          "Britain complained of a reading mania among young people, especially young women, who were said to be "
          "consuming novels so quickly that they could no longer think seriously. Some doctors warned that excessive "
          "reading could cause nervous exhaustion. Later, the radio, the comic book and the television were each "
          "accused, in turn, of shortening attention spans and harming children. Each time, the warnings came from "
          "respected teachers, doctors and politicians." " Their language was strikingly similar, even as the technologies changed completely."),
    ("C", "Looking back, many of these fears seem exaggerated, and some historians conclude that today's concerns "
          "about smartphones are simply the latest example of a recurring panic. Each generation, they argue, tends "
          "to blame the newest medium for problems that have deeper causes, and over time people adapt. Writing did "
          "change memory, but it also made possible science, law and literature on a scale that oral cultures could "
          "not achieve." " Novels, once condemned, are now assigned in schools. In the same way, they suggest, people may eventually learn to live comfortably with their "
          "phones."),
    ("D", "Other researchers think the comparison is misleading. A book or a television program does not track what "
          "holds your attention and adjust itself to keep you watching. Many apps do. In 1971, the economist Herbert "
          "Simon observed that an abundance of information creates a scarcity of attention. In the 1990s, the writer "
          "Michael Goldhaber developed this idea into the concept of an attention economy, in which human attention "
          "is the resource that companies compete for. Today, attention is measured, bought and sold in real time "
          "through online advertising." " Every extra minute a user spends on an app can be turned into income."),
    ("E", "There is also a difference of scale. A typical adult in a wealthy country now spends several hours a day "
          "on a phone and checks it dozens of times. Unlike a novel, a phone is always within reach, and it offers "
          "not one kind of content but every kind at once: messages, news, games, video and shopping. Researchers "
          "who are skeptical of moral panics still acknowledge that this combination of constant access and "
          "personalized design has no real historical precedent." " The phone also follows its owner to bed, to work and to the dinner table. Even the television, they note, stayed in one room "
          "of the house."),
    ("F", "The history of these debates offers a useful caution rather than a final answer. It suggests that we "
          "should be wary of dramatic claims, such as the popular idea that human attention spans are now shorter "
          "than a goldfish's, which has no scientific basis. But it also reminds us that technologies do reshape how "
          "people think, sometimes in ways nobody predicted. The question is not whether smartphones change us, but "
          "which changes we are willing to accept, and what we are prepared to do about the rest." " History cannot answer that question for us, but it can help us ask it more calmly."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("In the <i>Phaedrus</i>, a king warns that writing will weaken memory.", "TRUE"),
     "items": [
         I("Socrates himself wrote down the story about the Egyptian king.", "FALSE", "A",
           "we know about this argument only because Plato wrote it down",
           "Plato wrote it down; Socrates only tells the story in the dialogue."),
         I("Some eighteenth-century doctors believed that too much reading could cause nervous exhaustion.", "TRUE",
           "B", "Some doctors warned that excessive reading could cause nervous exhaustion",
           "<i>Excessive</i> = too much. A direct paraphrase."),
         I("The reading mania was more common in Germany than in Britain.", "NOT GIVEN", "B",
           "critics in Germany and Britain complained of a reading mania",
           "Both countries are mentioned, but they are not compared."),
         I("Herbert Simon invented the term attention economy.", "FALSE", "D",
           "Michael Goldhaber developed this idea into the concept of an attention economy",
           "Simon described the problem; Goldhaber developed the concept."),
         I("Researchers who doubt moral panics think smartphones are no different from earlier media.", "FALSE", "E",
           "has no real historical precedent",
           "Even skeptics admit smartphones are different: they have no precedent."),
     ]},
    {"type": "summary",
     "title": "Is this time different?",
     "box": [("A", "track"), ("B", "scarcity"), ("C", "resource"), ("D", "scale"), ("E", "precedent"),
             ("F", "ignore"), ("G", "surplus"), ("H", "weakness"), ("I", "price"), ("J", "cause")],
     "ex": "A",
     "text": "Critics of the panic view argue that apps, unlike books, {0} what holds a user's attention and change "
             "to keep them watching. Herbert Simon noted that plenty of information leads to a {1} of attention, and "
             "later writers described attention as a {2} that companies compete for. Phones also differ in {3}: they "
             "are always within reach and offer every kind of content at once. Even skeptical researchers admit that "
             "this situation has no historical {4}.",
     "items": [
         I("", "B", "D", "an abundance of information creates a scarcity of attention",
           "<i>Surplus</i> (G) is the opposite: plenty of information means too little attention."),
         I("", "C", "D", "human attention is the resource that companies compete for",
           "<i>Price</i> (I): attention is bought and sold, but it is called a resource."),
         I("", "D", "E", "There is also a difference of scale",
           "<i>Weakness</i> (H) is not mentioned; the difference is scale."),
         I("", "E", "E", "has no real historical precedent",
           "<i>Cause</i> (J) appears in C, about deeper causes, not about history."),
     ]},
    {"type": "short",
     "ex": ("In which century BCE was the <i>Phaedrus</i> written?", "fourth"),
     "items": [
         I("What did eighteenth-century critics call young people's enthusiasm for novels?", "reading mania", "B",
           "complained of a reading mania", "<i>Nervous exhaustion</i> was the illness doctors feared, not the name."),
         I("Apart from the radio and the television, which medium was accused of shortening attention spans?",
           "the comic book", "B", "the radio, the comic book and the television",
           "Accept <i>comic book</i>. <i>Novels</i> were accused of a different problem."),
         I("In which decade did Goldhaber develop the concept of an attention economy?", "1990s", "D",
           "In the 1990s, the writer Michael Goldhaber", "<i>1971</i> is when Simon made his observation."),
         I("Which animal appears in a popular claim about attention spans that has no scientific basis?",
           "goldfish", "F", "shorter than a goldfish's", "Only one animal is mentioned."),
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
COVER = {'about': 'The average smartphone user checks their phone dozens of times a day, often without deciding to. Apps are designed to be hard to put down, using notifications, endless feeds and rewards that arrive at unpredictable moments. Many people worry that this is damaging our ability to concentrate, while others say every new technology has caused similar fears. In this lesson you will explore how apps capture our attention, what the research really says, and how we can take back control.', 'facts': [('The first like', 'Facebook added its Like button in 2009. It quickly became one of the most copied features on the internet.', 'Meta / Facebook company history.'),
    ('Thousands of touches', 'In one 2016 study, the average participant touched their phone 2,617 times a day.', 'dscout research study, 2016.'),
    ('A word for our times', 'Doomscrolling, endlessly reading bad news on a screen, became a widely used word in 2020.', "Merriam-Webster, “Words We're Watching.”"),
    ('Rules at home', 'Steve Jobs told a journalist in 2010 that his own children had not used the newly released iPad and that he limited technology at home.', 'Interview reported in The New York Times, 2014.')], 'words': [('scroll', 'v.', '/skroʊl/', 'to move text or images up or down on a screen', 'He scrolled through the photos on his phone.'),
    ('vibration', 'n.', '/vaɪˈbreɪ.ʃən/', 'a fast, small shaking movement', 'I felt the vibration of my phone in my pocket.'),
    ('interruption', 'n.', '/ˌɪn.t̬əˈrʌp.ʃən/', 'something that stops an activity for a short time', 'The meeting continued after a short interruption.'),
    ('personalized', 'adj.', '/ˈpɝː.sən.əl.aɪzd/', 'made for one particular person', 'The app gives personalized music suggestions.'),
    ('moral panic', 'n.', '/ˌmɔːr.əl ˈpæn.ɪk/', 'a strong public fear that something is harming society', 'Video games caused a moral panic in the 1990s.'),
    ('attention span', 'n.', '/əˈten.ʃən ˌspæn/', 'how long a person can concentrate on one thing', 'Young children have a short attention span.'),
    ('reshape', 'v.', '/riːˈʃeɪp/', 'to change the form or structure of something', 'The internet has reshaped the music industry.'),
    ('exhaustion', 'n.', '/ɪɡˈzɑːs.tʃən/', 'the state of being extremely tired', 'After the marathon, she felt complete exhaustion.')], 'think': ['What is the first thing you do with your phone in the morning?', 'Do you think your attention span is shorter than it was five years ago? Why?']}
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
