"""Endangered Languages — why do languages disappear, and can they be brought back? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Endangered_Languages_Student_Pack.pdf
  advanced/Endangered_Languages_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/endangered_languages.py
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

SLUG = "Endangered_Languages"
TOPIC = FOOT_TOPIC = "Endangered Languages"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — why do languages disappear, and can they be brought back?"

INTERVIEW = [
    "How many languages do you speak or understand? How did you learn them?",
    "Do your grandparents use any words or expressions that younger people don't use? Give an example.",
    "Some people say the world would be simpler if everyone spoke one language. Do you agree? Why?",
    "Should schools teach local or Indigenous languages, even if few people speak them? Why or why not?",
    "If you could learn any language in the world, which would you choose? Why?",
]
SHORT_QS = "1, 3 and 5"

VOCAB = [
    ("endangered", "c"), ("extinct", "h"), ("fluent", "a"), ("heritage", "j"), ("revive", "e"), ("dominant", "f"),
    ("assimilate", "b"), ("bilingual", "i"), ("preserve", "d"), ("generation", "g"),
]
DEFS = {
    "a": "able to speak a language easily and well",
    "b": "to become part of a larger group and take on its culture",
    "c": "at risk of disappearing completely",
    "d": "to keep something safe so that it continues to exist",
    "e": "to bring something back into use",
    "f": "more powerful or more widely used than others",
    "g": "all the people born and living at about the same time",
    "h": "no longer existing",
    "i": "able to speak two languages",
    "j": "the traditions, language and culture passed down from earlier generations",
}
EX0 = ("dialect", "a form of a language spoken in one region")
BOX = ["endangered", "extinct", "fluent", "heritage", "revive", "dominant", "assimilate", "bilingual", "preserve",
       "generation"]
STRUCK = "bilingual"
EX2B = "Example: Many children in Wales grow up <b>bilingual</b>, speaking both Welsh and English."
PARA = (
    "Linguists estimate that around forty percent of the world's languages are {1}. A language usually begins to "
    "disappear when one {2} of parents stops passing it on to their children. Often, families move to cities and "
    "{3} into a larger culture, where a more {4} language, like English or Spanish, is needed for school and work. "
    "When the last speaker dies, the language becomes {5}. But the story doesn't always end there. Communities often "
    "record elderly speakers to {6} their stories and songs, and Hebrew shows that it is even possible to {7} a "
    "language that was no longer spoken at home. Today, many young people are proud of their {8} and work hard to "
    "become {9} in the language of their grandparents."
)
PARA_KEY = ["endangered", "generation", "assimilate", "dominant", "extinct", "preserve", "revive", "heritage",
            "fluent"]
KEY2B_WHY = ('6 vs 7: <i>preserve</i> = keep safe (recordings of stories); <i>revive</i> = bring back into use (a '
             'language "no longer spoken"). 4: <i>a more ___ language</i> needs an adjective (dominant).')
PRON = ("<i>heritage</i> /ˈhɛrɪtɪdʒ/, <i>assimilate</i> /əˈsɪməˌleɪt/, <i>endangered</i> /ɪnˈdeɪndʒərd/, "
        "<i>bilingual</i> /baɪˈlɪŋɡwəl/")
CLUE = ("Point out the clues that decide each gap: <i>one ___ of parents</i> needs a noun for people of the same age "
        "(generation); <i>become ___ in the language</i> needs an adjective (fluent).")

PRE_Q = "Before you listen. Why do you think some languages disappear? Write two ideas."
NOTES_EX = ("Numbers", "about <b>7,000</b> languages spoken in the world today")
NOTES = [
    ("Numbers", "many have fewer than a @1 speakers<br>up to @2 could disappear by the end of this century"),
    ("How languages die", "a process called language @3"),
    ("Why families shift", "dominant language = the language of schools, @4 and cities"),
    ("Why it matters", "languages hold names for local plants, animals and @5 patterns"),
    ("Revival 1: Hebrew", "now spoken by around @6 million people"),
    ("Revival 2: language nests", "first opened by Māori communities in New Zealand in @7<br>"
     "Hawaii, 1980s: fewer than @8 children could speak Hawaiian"),
    ("Revival 3: schools and the law", "2021 census: around @9 % of people in Wales can speak Welsh"),
    ("Technology", "Hawaiian and @10 are on major language-learning apps"),
]
LISTEN_KEY = [
    ("thousand", "many have fewer than a thousand speakers"),
    ("half", "up to half of today's languages could disappear"),
    ("shift", "a process called language shift"),
    ("jobs", "the language of schools, jobs and cities"),
    ("weather", "names for local plants, animals and weather patterns"),
    ("9 / nine", "now spoken by around nine million people"),
    ("1982", "opened by Māori communities in New Zealand in 1982"),
    ("50 / fifty", "fewer than fifty children could speak Hawaiian"),
    ("18 / eighteen", "around eighteen percent of people in Wales said they could speak Welsh"),
    ("Navajo", "Hawaiian and Navajo are both available on major language-learning apps"),
]
QS = [
    ("What is the lecture mainly about?",
     ["Why English is becoming the world's main language",
      "How the Hebrew language was created",
      "How languages die, why it matters, and how some have been revived",
      "Why children learn languages faster than adults"]),
    ("About what percentage of the world's languages are endangered?",
     ["About 40%", "About 10%", "About 75%", "About 90%"]),
    ("According to the professor, how do most languages die?",
     ["Their speakers suddenly die in wars or disasters.",
      "Linguists stop studying them.",
      "Their grammar becomes too simple.",
      "Parents stop passing them on to their children."]),
    ("Why does the professor mention the wooden sign in Welsh schools?",
     ["To show how schools once punished children for speaking a minority language",
      "To describe a traditional Welsh craft",
      "To argue that Welsh schools are too strict today",
      "To explain how children learned to write"]),
    ("What does the professor say about Manx?",
     ["It was revived by Ben-Yehuda.",
      "Its last native speaker died in 1974, but he had been recorded.",
      "It has never been written down.",
      "It is now spoken by nine million people."]),
    ("According to the professor, what was unusual about the revival of Hebrew?",
     ["It was paid for by the United Nations.",
      "It took only five years.",
      "The language had not been used in everyday life for centuries.",
      "It was learned mainly through apps."]),
    ("What is a language nest?",
     ["A program that surrounds young children with the language all day",
      "A dictionary of endangered words",
      "A university course for linguists",
      "A website where elders post recordings"]),
    ("What can be inferred about Welsh?",
     ["Its number of speakers is falling quickly among children.",
      "It has completely replaced English in Wales.",
      "Schools have helped it most among younger people.",
      "It became extinct in the nineteenth century."]),
    ("What is the professor's view of technology in language revival?",
     ["It is the most important tool.",
      "It is useful for visibility, but it can't replace speaking with family.",
      "It harms minority languages.",
      "It works only for Hawaiian and Navajo."]),
    ("What is the professor's main conclusion?",
     ["Endangered languages die naturally and can't be saved.",
      "Recording a language is enough to keep it alive.",
      "Governments should choose one national language.",
      "A language survives only if people use it at home and with their children."]),
]
KEY_3D = ["c", "a", "d", "a", "b", "c", "a", "c", "b", "d"]
WHY_3D = [
    ("Main idea", "a, b and d are not the topic; Hebrew is only one example."),
    ("Detail", "Of about 7,000 languages, about forty percent are endangered."),
    ("Detail", "Language shift: parents raise children in the dominant language; he rejects a."),
    ("Purpose", "Pupils caught speaking Welsh had to wear the sign as a punishment."),
    ("Detail", "Ned Maddrell, the last native speaker, died in 1974; linguists had recorded him."),
    ("Detail", "It had not been anyone's everyday language for centuries; a, b and d are not mentioned."),
    ("Detail", "Language nests surround young children with the language all day, taught by elders."),
    ("Inference", "About 18% speak Welsh, and the proportion is highest among school-age children."),
    ("Attitude", '"Technology can\'t replace speaking with family, but it makes the language visible."'),
    ("Main idea", '"Recording a language preserves it; only speaking it keeps it alive." b is the opposite.'),
]
MAIN_IDEA = ("Languages die when communities stop passing them on, usually because of economic or political pressure, "
             "but they can be revived if people use them at home and with their children.")

SPEAK_TITLE = "Ministry meeting"
SUMMARY_COVER = ("how languages die, why it matters, two ways communities have revived languages, and the "
                 "professor's conclusion.")
HOW_TITLE = "How the meeting works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Advisers:</b> read your card and plan a 1-minute pitch (2 min). <b>Minister:</b> plan your questions.",
    "Each adviser pitches for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the Minister asks hard questions and advisers respond to each other.",
    "The Minister chooses ONE main plan and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: Children <b>who hear the language from birth</b> become native speakers. Hawaiian, "
            "<b>which had fewer than fifty child speakers in the 1980s</b>, shows that this works.")
SITUATION = ("The government has $10 million over five years to save a regional language spoken by about 2,000 "
             "people, most of them over 60. Half of the money must go to ONE main plan.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Adviser", "Language nests for under-fives",
     "children who hear the language from birth become native speakers; the model worked for Māori and Hawaiian.",
     "results take a generation, and there are few elders left to teach."),
    ("Adviser", "Recording the elders",
     "if elders die before they are recorded, words, stories and songs are lost forever, so this is urgent.",
     "recordings preserve a language, but they don't create any new speakers."),
    ("Adviser", "Bilingual public schools",
     "every child in the region would study in both languages, which gives the language status and future teachers.",
     "it is expensive, and some parents worry that their children's English will suffer."),
    ("Adviser", "Apps and media",
     "a learning app, a TV channel and music make the language visible and cool for teenagers.",
     "many people download an app and never use it, and screens can't replace family."),
    ("Adviser", "Jobs and official status",
     "if the language is needed for government jobs and appears on signs, families will have a reason to use it.",
     "it may feel forced and could create resentment among people who don't speak it."),
]
CHAIR = ("Chair", "Minister of Culture",
         "give each adviser 1 minute, then ask hard questions: How many new speakers will this create? How soon? What "
         "happens after five years?",
         "At the end, choose ONE main plan and explain your decision in 30 seconds.")
USEFUL = ("A plan that… / The children, who…, … / The key point is that… / I see your point, but… / "
          "In the long term, …")
STAGE4 = [
    'Meeting set-up (2 min): groups of up to six. Read the five "How the meeting works" steps and the example opening '
    "aloud. Hand out the role cards: five advisers (Language nests, Recording the elders, Bilingual schools, Apps "
    "and media, Jobs and official status) and one Minister of Culture. With smaller groups, leave out Apps and media "
    "first, then Jobs and official status.",
    "Prep (2 min): advisers read their card and prepare a 1-minute pitch. The Minister prepares questions.",
    "Meeting (7 min): each adviser pitches (1 min), then open discussion. The Minister must choose one main plan and "
    "justify it in 30 seconds.",
    "Feedback (1 min): each Minister announces the decision and the deciding reason.",
]

GRAM_TITLE = "Relative clauses"
GRAM_SHORT = "Relative clauses"
DISC_PROMPT = "Discovery. Underline the relative clause in each sentence. Does it have commas?"
DISC_EX = "Example: Manx is a language <b>that was almost lost</b>. (no commas)"
DISCOVERY = [
    "A language that no children are learning is in serious danger.",
    "Children whose parents spoke a minority language were often punished at school for using it.",
    "Ned Maddrell, who died in 1974, was the last native speaker of Manx.",
    "Hebrew, which had not been used in daily life for centuries, is now spoken by around nine million people.",
    "Programs called language nests surround young children with the language all day.",
    "Communities trying to save their languages now use apps and social media.",
]
GT_HEAD = ["Type", "Form and example"]
GT_ROWS = [
    ["Defining (no commas)", "says which one: <b>that / who / which / whose</b>"],
    ["Non-defining (commas)", "adds extra information: <b>who / which / whose</b>, never <i>that</i>"],
    ["<b>where / when</b>", "<i>the village <b>where</b> she grew up</i>; <i>the year <b>when</b> it died</i>"],
    ["Reduced with <b>-ing</b> (active)", "<i>people (who are) <b>trying</b> to save it</i>"],
    ["Reduced with past participle (passive)", "<i>a program (which is) <b>called</b> a language nest</i>"],
]
PARTB_PROMPT = "Combine each pair, using the word or method in brackets. Add commas where needed."
PARTB_EX = "Example: Manx is spoken again. It nearly died. <i>(which)</i> → <b>Manx, which nearly died, is spoken again.</b>"
PARTB = [
    "Ned Maddrell died in 1974. He was the last native speaker of Manx. <i>(who)</i>",
    "Many children learn Welsh at school. Their parents don't speak it. <i>(whose)</i>",
    "This is the village. My grandmother grew up there. <i>(where)</i>",
    "Some volunteers live in the village. They teach the language. <i>(reduce: -ing)</i>",
    "Some words were borrowed from Spanish. They aren't used now. <i>(reduce: past participle)</i>",
    "Hawaiian was nearly lost in the 1980s. It is now taught in many schools. <i>(which)</i>",
]
BUILD_EX = ("Example: that / the language / is dying / children don't learn → <b>The language that children don't "
            "learn is dying.</b>")
BUILD = [
    "my grandmother, / who / still speaks Manx, / is ninety",
    "whose / the man / parents spoke Welsh / taught me",
    "where / this is / the school / I learned Welsh",
    "called / a program / language nests / started in 1982",
    "living / people / in the city / often lose their language",
]
KEY_5A = [
    "<i>that no children are learning</i> (defining)",
    "<i>whose parents spoke a minority language</i> (defining)",
    "<i>, who died in 1974,</i> (non-defining)",
    "<i>, which had not been used…,</i> (non-defining)",
    "<i>called language nests</i> (reduced: past participle)",
    "<i>trying to save their languages</i> (reduced: -ing)",
]
KEY_5B = [
    "Ned Maddrell, who died in 1974, was the last native speaker of Manx.",
    "Many children whose parents don't speak Welsh learn it at school.",
    "This is the village where my grandmother grew up.",
    "Volunteers living in the village teach the language.",
    "Some words borrowed from Spanish aren't used now.",
    "Hawaiian, which was nearly lost in the 1980s, is now taught in many schools.",
]
KEY_5C = [
    "My grandmother, who still speaks Manx, is ninety.",
    "The man whose parents spoke Welsh taught me.",
    "This is the school where I learned Welsh.",
    "A program called language nests started in 1982.",
    "People living in the city often lose their language.",
]
STAGE5 = [
    "Discovery (5 min): students underline the relative clauses in the six lecture extracts in Part A and note which "
    "have commas.",
    "Concept check (3 min): write <i>My brother who lives in Cardiff speaks Welsh</i> and <i>My brother, who lives in "
    'Cardiff, speaks Welsh</i>. Ask "Which speaker has more than one brother?" (the first: the clause says which '
    "one). Then show how sentences 5 and 6 are shortened: <i>programs (which are) called…, communities (that are) "
    "trying…</i>. Remind students that <i>that</i> never follows a comma.",
    "Controlled practice (7 min): pairs combine the six pairs of sentences in Part B, using the word or method in "
    "brackets.",
]

PROF = ("Professor Mendes",
        "Some governments spend large amounts of money to save languages that only a few thousand people speak, for "
        "example by printing official documents and road signs in those languages. Critics argue that the money would "
        "be better spent teaching everyone a major world language. Should governments spend public money to save "
        "endangered languages? Why or why not?")
POST1 = ("Elena",
         "Yes. A language carries a culture, its history and its knowledge of the local environment. Once it's gone, "
         "it's gone forever, so even a small community deserves support. The cost is tiny compared with other "
         "government spending.")
POST2 = ("Jamal",
         "I'm not convinced. Young people need English, Spanish or Chinese to compete for jobs. If a community really "
         "wants to keep its language, it should organize that itself rather than relying on taxpayers.")
MODEL_POST = (
    "Elena and Jamal both raise valid concerns, but they assume that people must choose between a local language and "
    "a global one. In fact, children who grow up bilingual often learn a third language more easily. Wales, where "
    "many children study in Welsh, still produces students who are fluent in English. So the most effective "
    "spending, in my view, is not on road signs, which few people read closely, but on bilingual schools that "
    "protect a community's heritage while preparing children for the global job market. Admittedly, bilingual "
    "education costs more at first. However, a policy that gives young people two languages instead of one seems "
    "like a good investment for any country."
)
MODEL_WHY = ("Why it scores well: a new idea (bilingual schools, not a choice between languages) instead of simply "
             "choosing Elena or Jamal; six relative clauses (<i>who grow up…, where many children…, who are fluent…, "
             "which few people read…, that protect…, that gives…</i>); a concession (<i>Admittedly… However</i>); "
             "lesson terms (<i>bilingual, fluent, heritage</i>).")

EMAIL = ("You recently downloaded a free app that teaches an endangered language, and you would like it to improve. "
         "Write an email to the app's founder, Ms. Kealoha. In your email:",
         ["explain why you started learning the language",
          "describe one thing you like about the app",
          "suggest one feature that would help learners like you"],
         "Ms. Kealoha, Founder")

TOPIC_ROW = "Endangered languages: why do languages disappear, and can they be brought back?"
GRAMMAR_ROW = ("Relative clauses: defining and non-defining (<i>that, who, which, whose, where</i>), and reduced "
               "clauses with <i>-ing</i> and past participles")
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute linguistics lecture, summarize it "
        "in 60 seconds, use 10 topic words with correct collocations, add precise information with defining, "
        "non-defining and reduced relative clauses, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the short pauses at the commas around non-defining clauses"
HW_SETUP = ("Elicit polite language for suggestions (<i>It would be really helpful if…</i>) and one feature that "
            "helps people learn a language.")

LECTURE_TITLE = "When Languages Fall Silent"
SPEAKER = "Professor (male), introductory linguistics class."
LECTURE_START = "All right, good morning."
SECOND_HALF = ("revival: Hebrew, language nests and Welsh", "So can a language come back?")
LECTURE = [
    "All right, good morning. There are roughly seven thousand languages spoken in the world today. Here's a striking "
    "fact: about forty percent of them are endangered, and many have fewer than a thousand speakers. Linguists "
    "estimate that up to half of today's languages could disappear by the end of this century. So today I want to "
    "look at how languages die, why it matters, and whether they can be brought back.",
    "Languages rarely die because every speaker suddenly disappears. They die through a process called language "
    "shift. Parents who speak a minority language decide, often for good reasons, to raise their children in the "
    "dominant language of the country. A language that no children are learning is in serious danger. Once the "
    "youngest fluent speakers are grandparents, the language usually has only a few decades left.",
    "Why do families shift? Usually it's about opportunity. The dominant language is the language of schools, jobs "
    "and cities. But there's a darker history, too. In many countries, governments tried to force minority groups "
    "to assimilate. Children whose parents spoke a minority language were often punished at school for using it. In "
    "nineteenth-century Wales, pupils caught speaking Welsh in some schools had to wear a wooden sign around their "
    "necks.",
    "Why does it matter? Because a language isn't just a set of words. It holds knowledge. Many Indigenous languages "
    "contain detailed names for local plants, animals and weather patterns, knowledge that took centuries to build. "
    "When a language dies, much of that knowledge disappears with it. Take Manx, the language of the Isle of Man. "
    "Ned Maddrell, who died in 1974, was the last native speaker of Manx. Fortunately, linguists had recorded him.",
    "So can a language come back? The most famous case is Hebrew. For centuries, Hebrew was used for religion and "
    "writing, but it wasn't anyone's everyday language. In the late nineteenth century, Eliezer Ben-Yehuda and others "
    "began using it at home and creating words for modern life. Hebrew, which had not been used in daily life for "
    "centuries, is now spoken by around nine million people.",
    "Most communities don't have the resources of a nation, so they've developed other methods. One of the most "
    "successful is the language nest. Programs called language nests surround young children with the language all "
    "day. They are usually taught by fluent elders. The first ones were opened by Māori communities in New Zealand in 1982. "
    "Hawaiians copied the model in the 1980s, at a time when fewer than fifty children could speak Hawaiian. Today, "
    "thousands of students have studied in Hawaiian-language schools.",
    "A third approach uses schools and the law. Wales passed laws giving Welsh equal status with English in public "
    "life, and today many children are taught entirely in Welsh. In the 2021 census, around eighteen percent of "
    "people in Wales said they could speak Welsh, and the proportion was highest among school-age children.",
    "Finally, technology. Communities trying to save their languages now use apps and social media. Hawaiian and "
    "Navajo are both available on major language-learning apps, and young speakers post videos and music in "
    "languages their grandparents were told to abandon. Technology can't replace speaking with family, but it makes "
    "the language visible and, for many teenagers, cool.",
    "So, what's the lesson? Languages don't die naturally, like living things; they die when people stop passing them "
    "on, usually because of economic or political pressure. And they can come back, but only when a community "
    "decides to use the language at home and with its children. Recording a language preserves it; only speaking it "
    "keeps it alive.",
]
SUMMARY_MODEL = (
    "The lecture was about endangered languages. About forty percent of the world's seven thousand languages are in "
    "danger. Languages usually die through language shift, when parents stop passing them on, often because of "
    "economic pressure or because governments forced minorities to assimilate. When a language dies, knowledge about "
    "plants, animals and the environment can be lost. The professor then described revivals. Hebrew came back into "
    "daily life and is now spoken by around nine million people. Language nests in New Zealand and Hawaii surround "
    "young children with the language, and Wales uses schools and the law. Technology helps too. He concluded that a "
    "language survives only if people speak it at home."
)
REPEAT = [
    "Languages don't die naturally.",
    "Children are the key to survival.",
    "A language is more than a set of words.",
    "About forty percent of the world's languages are endangered.",
    "Ned Maddrell, who died in 1974, was the last native speaker of Manx.",
    "Programs called language nests surround young children with the language all day.",
    "Recording a language preserves it, but only speaking it keeps it alive.",
]

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why):
    return {"q": q, "a": a, "p": p, "quote": quote, "why": why}


READ_TITLE = "Saving Words in the Digital Age"
READ_SUB = "What technology can and cannot do for disappearing languages"
READ = [
    ("A", "Of the roughly 7,000 languages spoken in the world today, around 40 percent are considered endangered, "
          "many with only a few hundred or a few dozen speakers left. For most of history, when the last speakers of "
          "a language died, the language disappeared with them, leaving at most a few words written down by "
          "travelers or missionaries. Today, linguists have tools that earlier generations could only imagine, and "
          "many communities are using digital technology in an effort to make sure that this does not happen again. "
          "The question is how much these tools can really achieve on their own." " Some linguists are hopeful, while others fear that technology mainly helps languages that are "
          "already strong."),
    ("B", "The first task is documentation. Since the early 2000s, organizations such as the Endangered Languages "
          "Archive have supported linguists who travel to communities and record speakers telling stories, "
          "explaining traditions and describing everyday activities. These recordings are transcribed, translated "
          "and stored in digital archives, where they can be preserved and, with the community's permission, shared. "
          "An hour of recording can take many hours to transcribe, so the work is slow and expensive. Even so, for "
          "some languages these recordings are now the only record of how the language sounded." " Linguists also record conversations, because everyday speech often contains words and grammar "
          "that formal storytelling does not."),
    ("C", "Recordings alone, however, do not keep a language alive. A language survives only if people use it in "
          "daily life, and especially if children learn it. For this reason, many projects now focus on helping "
          "communities teach their languages. In 2018, the language-learning app Duolingo added courses in Hawaiian "
          "and Navajo, developed with native speakers, and smaller organizations have built apps, online "
          "dictionaries and keyboards for dozens of other languages. Being able to type a language on a phone, "
          "campaigners say, makes young speakers feel that it belongs in the modern world rather than only in the "
          "past."),
    ("D", "Social media has created new spaces too. Speakers of minority languages who live far apart can now chat, "
          "post videos and share music in their own language. In some cases, teenagers who were embarrassed to speak "
          "their parents' language at school have become proud of it online. Researchers caution, though, that the "
          "internet can also speed up language shift: most online content is in a small number of dominant "
          "languages, and young people who spend hours online may hear their community language less than before. "
          "The same phone that carries a heritage language app also carries endless entertainment in English." " Whether social media helps or harms a language may depend on how the community chooses to use it."),
    ("E", "Technology also raises difficult questions about ownership. Some communities have songs, ceremonies or "
          "stories that are traditionally shared only with certain people, such as elders or members of a "
          "particular family. Once these are uploaded to an open archive, control is lost. In response, several "
          "archives now allow communities to decide who may listen to each recording, and some indigenous groups "
          "have created their own archives with their own rules. Linguists increasingly see themselves as partners "
          "of the community rather than outside experts collecting data for their own research." " This shift has made some projects slower, but it has also built greater trust."),
    ("F", "Despite these efforts, many experts warn against expecting too much from technology. An app can teach "
          "vocabulary, but it cannot provide the daily conversations through which children absorb a language "
          "naturally. The most successful revivals, such as those of Hebrew and Māori, have depended on families, "
          "schools and political support. Digital tools, in this view, are valuable helpers, but the future of each "
          "language will still be decided at home, in the words parents choose to speak to their children."),
]
RTASKS = [
    {"type": "headings",
     "list": ["Who controls sacred knowledge?", "The high cost of printing dictionaries",
              "Teaching tools for a new generation", "The scale of the problem, and new hope",
              "Technology as a helper, not a solution", "Recording the voices of the last speakers",
              "Why governments ban minority languages", "Online spaces: opportunity and risk"],
     "ex": ("A", 3),
     "items": [
         I("B", "vi", "B", "record speakers telling stories",
           "B is about documentation. Not ii: the cost mentioned is transcription, and nothing is printed."),
         I("C", "iii", "C", "many projects now focus on helping communities teach their languages",
           "Apps and keyboards for young learners. Not v: C presents technology positively; the warning is in F."),
         I("D", "viii", "D", "the internet can also speed up language shift",
           "D gives benefits (pride online) and risks (dominant languages). Not vii: no government ban is mentioned."),
         I("E", "i", "E", "Technology also raises difficult questions about ownership",
           "Songs and ceremonies shared only with certain people. Not vi: E is about access, not recording."),
         I("F", "v", "F", "Digital tools, in this view, are valuable helpers",
           "Apps help but cannot replace family conversation. Not iii: F stresses limits, not new teaching tools."),
     ]},
    {"type": "tfng",
     "ex": ("Around 40 percent of the world's languages are considered endangered.", "TRUE"),
     "items": [
         I("Transcribing a recording usually takes less time than making it.", "FALSE", "B",
           "An hour of recording can take many hours to transcribe",
           "The passage says the opposite: transcription takes many times longer."),
         I("Duolingo's Hawaiian course was more popular than its Navajo course.", "NOT GIVEN", "C",
           "Duolingo added courses in Hawaiian and Navajo",
           "Both courses are mentioned, but nothing is said about how many people took them."),
         I("Some teenagers have become prouder of their community language through social media.", "TRUE", "D",
           "have become proud of it online", "A direct paraphrase."),
         I("All language archives now let communities restrict access to their recordings.", "FALSE", "E",
           "several archives now allow communities to decide who may listen",
           "<i>Several</i>, not all. Some groups built their own archives because of this."),
     ]},
    {"type": "short",
     "ex": ("Roughly how many languages are spoken in the world today?", "7,000"),
     "items": [
         I("In which year did Duolingo add courses in Hawaiian and Navajo?", "2018", "C", "In 2018, the "
           "language-learning app Duolingo added courses", "Only one year is given in the passage."),
         I("Apart from apps and online dictionaries, what have smaller organizations built for dozens of languages?",
           "keyboards", "C", "apps, online dictionaries and keyboards",
           "<i>Courses</i> were Duolingo's, not the smaller organizations'."),
         I("According to paragraph D, most online content is in a small number of which kind of languages?",
           "dominant languages", "D", "a small number of dominant languages",
           "<i>Minority</i> or <i>heritage</i> languages are the opposite."),
         I("Besides families and schools, what did the most successful revivals depend on?", "political support",
           "F", "depended on families, schools and political support",
           "<i>Apps</i> or <i>digital tools</i> are described as helpers, not what revivals depended on."),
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
COVER = {'about': 'About 7,000 languages are spoken in the world today, but many have only a few elderly speakers left. When children stop learning a language, it can disappear within a generation, taking with it songs, stories, knowledge of plants and animals, and unique ways of seeing the world. Some communities have brought their languages back from the edge. In this lesson you will explore why languages die, what is lost when they do, and what can be done to keep them alive.', 'facts': [('A country of languages', 'Papua New Guinea, with about 10 million people, has more than 800 living languages, more than any other country.', 'Ethnologue, Papua New Guinea profile.'),
    ('Whistling to talk', 'On La Gomera in the Canary Islands, people can communicate across valleys in Silbo Gomero, a whistled form of Spanish taught in local schools since 1999.', 'UNESCO Intangible Cultural Heritage list, 2009.'),
    ('A few giants', "About half of the world's population speaks one of just two dozen or so languages as a first language.", 'Ethnologue, language size summaries.'),
    ('Online in hundreds', 'Wikipedia is written in more than 300 languages, including many with only a small number of speakers.', 'Wikimedia Foundation, list of Wikipedias.')], 'words': [('linguist', 'n.', '/ˈlɪŋ.ɡwɪst/', 'a person who studies languages scientifically', 'The linguist recorded the last speakers of the language.'),
    ('transcribe', 'v.', '/trænˈskraɪb/', 'to write down exactly what someone said', 'It took hours to transcribe the interview.'),
    ('campaigner', 'n.', '/kæmˈpeɪ.nɚ/', 'a person who works to achieve a social or political change', 'Campaigners asked the city to protect the old park.'),
    ('language nest', 'n.', '/ˈlæŋ.ɡwɪdʒ ˌnest/', 'a preschool where young children hear only a heritage language', 'Her daughter goes to a language nest where elders speak only Māori.'),
    ('archive', 'n.', '/ˈɑːr.kaɪv/', 'a collection of historical records or recordings', 'The museum keeps an archive of old photographs.'),
    ('elder', 'n.', '/ˈel.dɚ/', 'an older, respected member of a community', 'The village elders told stories about the past.'),
    ('indigenous', 'adj.', '/ɪnˈdɪdʒ.ə.nəs/', 'belonging to the people who first lived in a place', 'Many indigenous languages are spoken in Brazil.'),
    ('ceremony', 'n.', '/ˈser.ə.moʊ.ni/', 'a formal event with traditional actions', 'The wedding ceremony took place by the sea.')], 'think': ['Do you speak, or know someone who speaks, a language that few people use?', 'If a language has only a few speakers left, is it worth trying to save it? Why?']}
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
