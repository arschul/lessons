"""Space Debris — why is the space around Earth getting dangerously crowded? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Space_Debris_Student_Pack.pdf
  advanced/Space_Debris_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/space_debris.py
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

SLUG = "Space_Debris"
TOPIC = FOOT_TOPIC = "Space Debris"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — why is the space around Earth getting crowded, and who should clean it up?"

INTERVIEW = [
    "Would you like to travel into space one day? Why or why not?",
    "How much do you depend on satellites in daily life, for example for maps or the weather? Explain.",
    "Some people say space exploration is a waste of money while there are problems on Earth. Do you agree? Why?",
    "Who should pay to clean up pollution: the companies that cause it or the government? Why?",
    "Describe a rule at your school, job or in your city that you think is unnecessary. Why?",
]
SHORT_QS = "1, 3 and 4"

VOCAB = [
    ("orbit", "e"), ("collision", "a"), ("fragment", "h"), ("obsolete", "c"), ("trajectory", "j"), ("cascade", "b"),
    ("liable", "f"), ("dispose of", "i"), ("regulate", "d"), ("congested", "g"),
]
DEFS = {
    "a": "an accident in which two moving objects hit each other",
    "b": "a series of events in which each one causes the next",
    "c": "no longer used because something newer exists",
    "d": "to control an activity by using rules",
    "e": "to travel in a curved path around a planet",
    "f": "legally responsible for paying for damage",
    "g": "too full of traffic or objects",
    "h": "a small piece that has broken off something",
    "i": "to get rid of something",
    "j": "the path an object follows as it moves through the air or space",
}
EX0 = ("satellite", "an object sent into space to travel around the Earth")
BOX = ["orbit", "collision", "fragment", "obsolete", "trajectory", "cascade", "liable", "dispose of", "regulate",
       "congested"]
STRUCK = "orbit"
EX2B = "Example: More than ten thousand working satellites now <b>orbit</b> the Earth."
PARA = (
    "Low Earth orbit is becoming dangerously {1}. Thousands of satellites are {2}, so they no longer do any useful "
    "work, but they stay in space for decades. When two objects crash, the {3} produces thousands of new pieces, and "
    "even a tiny {4} of metal can destroy a working satellite. Scientists fear a {5}: each crash would create more "
    "debris, which would cause more crashes. To predict the {6} of each piece, agencies track it with radar. Many "
    "experts say that countries must {7} the use of space more strictly and that companies should be required to "
    "{8} their satellites safely at the end of their missions. Under international law, a country is {9} for damage "
    "caused by objects it launches."
)
PARA_KEY = ["congested", "obsolete", "collision", "fragment", "cascade", "trajectory", "regulate", "dispose of",
            "liable"]
KEY2B_WHY = ('3 vs 5: <i>collision</i> is one crash ("when two objects crash"); <i>cascade</i> is a chain of events '
             '("each crash would create more…"). 9: <i>liable for</i> damage.')
PRON = ("<i>obsolete</i> /ˌɑbsəˈlit/, <i>trajectory</i> /trəˈdʒɛktəri/, <i>cascade</i> /kæˈskeɪd/, "
        "<i>liable</i> /ˈlaɪəbəl/")
CLUE = ("Point out the clues that decide each gap: <i>a tiny ___ of metal</i> needs a noun for a small piece "
        "(fragment); <i>is ___ for damage</i> needs an adjective meaning responsible (liable).")

PRE_Q = "Before you listen. What problems could old satellites and rocket parts cause in space? Write two ideas."
NOTES_EX = ("Definition", "space debris = human-made objects in orbit with no <b>purpose</b>")
NOTES = [
    ("How much debris", "working satellites: more than @1<br>tracked pieces over 10 cm: more than @2"),
    ("Why it is dangerous", "a fragment the size of a @3 can destroy a satellite<br>the space station has changed orbit more than @4 times<br>"
     "below about @5 km → most objects burn up within a few years"),
    ("2009 collision", "the first accidental collision between two whole @6"),
    ("Weapons tests", "2021: astronauts had to shelter in their @7"),
    ("Current rules", "US: low satellites must come down within @8 years after the mission"),
    ("Clean-up technology", "nets, @9, robotic arms, magnetic plates"),
    ("Conclusion", "orbit = a shared @10"),
]
LISTEN_KEY = [
    ("10,000 / ten thousand", "more than ten thousand working satellites around the Earth"),
    ("30,000 / thirty thousand", "track more than thirty thousand pieces larger than about ten centimeters"),
    ("marble", "even a fragment the size of a marble can destroy a satellite"),
    ("30 / thirty", "has had to change its orbit more than thirty times"),
    ("500 / five hundred", "below about five hundred kilometers"),
    ("satellites", "the first accidental collision between two whole satellites"),
    ("spacecraft", "astronauts had to shelter in their spacecraft"),
    ("5 / five", "bring low satellites down within five years after their missions end"),
    ("harpoons", "nets, harpoons, robotic arms, and magnetic plates"),
    ("resource", "orbit is a shared resource"),
]
QS = [
    ("What is the lecture mainly about?",
     ["How satellites help with weather forecasts",
      "The history of the International Space Station",
      "Why space debris is a growing danger and how it might be managed",
      "How rockets are launched into orbit"]),
    ("Which of the following does the professor give as an example of space debris?",
     ["A working weather satellite", "A glove lost by an astronaut in 1965", "A meteor",
      "The International Space Station"]),
    ("According to the professor, why is even small debris dangerous?",
     ["It is radioactive.", "It blocks radio signals.", "It travels at extremely high speed.",
      "It falls to Earth quickly."]),
    ("What did Donald Kessler warn about in 1978?",
     ["A cascade of collisions could make some orbits unusable.",
      "Satellites would become too expensive.",
      "The space station would fall to Earth.",
      "Rockets would run out of fuel."]),
    ("Why does the professor mention the 2009 collision?",
     ["To show that weapons tests create debris",
      "To show how quickly debris can multiply after one accident",
      "To criticize the American company",
      "To explain how satellites communicate"]),
    ("What happened in 2007?",
     ["Two satellites collided over Siberia.",
      "A space station was evacuated.",
      "Russia destroyed one of its satellites.",
      "China destroyed one of its own satellites, creating thousands of fragments."]),
    ("What is the professor's opinion of weapons tests that destroy satellites?",
     ["They are necessary for national security.",
      "They should never be carried out again.",
      "They create less debris than collisions.",
      "They are acceptable if they are done at high altitude."]),
    ("What does the professor say about international law?",
     ["It does not require operators to remove old satellites.",
      "It requires removal within five years.",
      "It bans private companies from space.",
      "It was written in 2009."]),
    ("According to the professor, what is the main limitation of clean-up technology?",
     ["It works only on small fragments.",
      "It is illegal in most countries.",
      "Each mission removes one object at a high cost.",
      "It cannot be tested in space."]),
    ("What can be inferred from the professor's conclusion?",
     ["Clean-up missions will soon solve the problem.",
      "Each country should deal with debris on its own.",
      "Fewer satellites should be used for weather forecasts.",
      "Preventing new debris is more urgent than removing old debris."]),
]
KEY_3D = ["c", "b", "c", "a", "b", "d", "b", "a", "c", "d"]
WHY_3D = [
    ("Main idea", "a, b and d are only background details."),
    ("Detail", "Debris has no purpose, so a working satellite (a) is not debris; meteors (c) are natural."),
    ("Detail", "Objects move at ~28,000 km/h, many times faster than a bullet."),
    ("Detail", "One collision creates fragments that cause more collisions, in a cascade."),
    ("Purpose", "One accident created about 2,000 fragments, many still in orbit."),
    ("Detail", "China's 2007 test was the worst single debris event; c happened in 2021."),
    ("Attitude", '"In my view, countries mustn\'t carry out these tests again."'),
    ("Detail", "Operators don't have to remove old satellites; the five-year rule (b) is a US rule."),
    ("Detail", "Each mission removes one object and costs millions of dollars."),
    ("Inference", '"We need to stop creating new debris before we can clean up the old."'),
]
MAIN_IDEA = ("Space debris is a fast-growing danger that could trigger a cascade of collisions, and because clean-up "
             "is slow and expensive, the priority must be stricter international rules to stop new debris.")

SPEAK_TITLE = "Treaty negotiation"
SUMMARY_COVER = ("what space debris is, why it is dangerous, the Kessler syndrome, one example, and the professor's "
                 "conclusion.")
HOW_TITLE = "How the negotiation works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Delegates:</b> read your card and plan a 1-minute statement (2 min). <b>President:</b> plan your questions.",
    "Each delegate speaks for 1 minute. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the President asks hard questions and delegates respond to each other.",
    "The President chooses ONE main rule for the treaty and explains the decision in 30 seconds.",
]
EX_PITCH = ("Example opening: Countries that create debris <b>must pay to remove it</b>. Otherwise, nobody <b>has "
            "to</b> take responsibility, and orbit becomes a garbage dump.")
SITUATION = ("A United Nations conference is negotiating a new space debris treaty. Today, the delegates must agree "
             "on ONE main rule about who pays to clean up orbit.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Delegate", "Space power: the polluter pays",
     "countries and companies that created debris must pay to remove it, in proportion to how much they left.",
     "much debris is decades old, and some of it was left by a country that no longer exists."),
    ("Delegate", "Satellite company: a global fund",
     "every launch pays a small fee into a fund for clean-up missions, so the costs are fair and predictable.",
     "new companies would pay for problems that governments created decades ago."),
    ("Delegate", "Developing country: protect access",
     "countries just starting space programs mustn't be blocked by expensive rules written by richer nations.",
     "if everyone launches without rules, orbit will become unusable for everyone."),
    ("Delegate", "Agency scientist: strict deadlines",
     "satellites must be removed within five years after their missions end; preventing debris is cheaper than "
     "cleaning it.",
     "deadlines don't remove any of the debris that is already up there."),
    ("Delegate", "Clean-up start-up: pay per removal",
     "governments should pay companies like ours for each object removed, which would quickly create a new industry.",
     "each mission removes only one object and costs millions of dollars."),
]
CHAIR = ("Chair", "Conference President",
         "give each delegate 1 minute, then ask hard questions: Who pays for old debris? Is it fair to poorer "
         "countries? How will the rule be enforced?",
         "At the end, choose ONE main rule for the treaty and explain your decision in 30 seconds.")
USEFUL = ("Every country must… / We need to… / Companies shouldn't have to… / I understand your concern, but… / "
          "As a compromise, …")
STAGE4 = [
    'Negotiation set-up (2 min): groups of up to six. Read the five "How the negotiation works" steps and the example '
    "opening aloud. Hand out the role cards: five delegates (Space power, Satellite company, Developing country, "
    "Agency scientist, Clean-up start-up) and one Conference President. With smaller groups, leave out the Clean-up "
    "start-up first, then the Agency scientist.",
    "Prep (2 min): delegates read their card and prepare a 1-minute statement. The President prepares questions.",
    "Negotiation (7 min): each delegate speaks (1 min), then open discussion. The President must choose one main "
    "rule and justify it in 30 seconds.",
    "Feedback (1 min): each President announces the rule and the deciding reason.",
]

GRAM_TITLE = "Obligation and necessity"
GRAM_SHORT = "Obligation"
DISC_PROMPT = "Discovery. Underline the words that express obligation, necessity or prohibition."
DISC_EX = "Example: Every new satellite <b>is required to</b> have a disposal plan."
DISCOVERY = [
    "The International Space Station has had to change its orbit more than thirty times to avoid debris.",
    "Astronauts had to shelter in their spacecraft while the station passed through the cloud.",
    "In my view, countries mustn't carry out these tests again.",
    "However, under international law, operators don't have to remove their old satellites.",
    "In the United States, companies must now bring low satellites down within five years after their missions end.",
    "We need to stop creating new debris before we can clean up the old.",
]
GT_HEAD = ["Meaning", "Modal or phrase"]
GT_ROWS = [
    ["Strong obligation", "<b>must</b>, <b>have to</b>, <b>be required to</b>"],
    ["Necessity", "<b>need to</b>, <b>it is essential that</b>"],
    ["Advice or weaker obligation", "<b>should</b>, <b>ought to</b>"],
    ["No obligation (it isn't necessary)", "<b>don't have to</b>, <b>don't need to</b>, <b>needn't</b>"],
    ["Prohibition (it isn't allowed)", "<b>mustn't</b>, <b>aren't allowed to</b>"],
]
PARTB_PROMPT = "Rewrite each sentence with the word or words in brackets. Keep the meaning the same."
PARTB_EX = "Example: It's compulsory to file a plan. <i>(must)</i> → <b>You must file a plan.</b>"
PARTB = [
    "It is necessary for engineers to track every large object. <i>(need)</i>",
    "It isn't necessary for small satellites to carry extra fuel. <i>(don't have to)</i>",
    "Operators are not allowed to leave dead satellites in busy orbits. <i>(mustn't)</i>",
    "Last year, the station was forced to change its orbit twice. <i>(had to)</i>",
    "The law obliges companies to share their tracking data. <i>(required)</i>",
    "My advice is that governments fund clean-up missions. <i>(should)</i>",
]
BUILD_EX = "Example: must / satellites / a disposal plan / have → <b>Satellites must have a disposal plan.</b>"
BUILD = [
    "had to / the astronauts / shelter / in their spacecraft",
    "don't / operators / have to / pay for clean-up",
    "are required to / companies / their old satellites / remove",
    "mustn't / countries / destroy / satellites in orbit",
    "need to / we / stop creating / new debris",
]
KEY_5A = [
    "<i>has had to</i> (obligation, present perfect)",
    "<i>had to</i> (past obligation)",
    "<i>mustn't</i> (prohibition)",
    "<i>don't have to</i> (no obligation)",
    "<i>must</i> (a rule)",
    "<i>need to</i> (necessity)",
]
KEY_5B = [
    "Engineers need to track every large object.",
    "Small satellites don't have to carry extra fuel.",
    "Operators mustn't leave dead satellites in busy orbits.",
    "Last year, the station had to change its orbit twice.",
    "Companies are required to share their tracking data.",
    "Governments should fund clean-up missions.",
]
KEY_5C = [
    "The astronauts had to shelter in their spacecraft.",
    "Operators don't have to pay for clean-up.",
    "Companies are required to remove their old satellites.",
    "Countries mustn't destroy satellites in orbit.",
    "We need to stop creating new debris.",
]
STAGE5 = [
    "Discovery (5 min): students underline the modals and phrases of obligation in the six lecture extracts in Part A.",
    'Concept check (3 min): contrast sentences 3 and 4. Ask "Is it wrong to remove old satellites?" (No: <i>don\'t '
    'have to</i> = not necessary.) "Is it OK to test these weapons?" (No: <i>mustn\'t</i> = not allowed.) Point out '
    "that <i>must</i> has no past form, so we use <i>had to</i>, and that <i>be required to</i> is common in formal "
    "and legal English.",
    "Controlled practice (7 min): pairs rewrite the six sentences in Part B with the words in brackets, keeping the "
    "meaning.",
]

PROF = ("Professor Kowalski",
        "Private companies now launch thousands of satellites to provide internet access around the world. Supporters "
        "say this brings fast internet to remote areas and poorer countries. Critics say it crowds orbit, increases "
        "the risk of collisions and makes the night sky harder for astronomers to study. Should governments limit the "
        "number of satellites one company can launch? Why or why not?")
POST1 = ("Chloe",
         "Yes. Orbit is shared by everyone, but a few companies are taking most of it. If we don't set limits now, "
         "there won't be any safe space left for future scientific missions.")
POST2 = ("Rafael",
         "No. These satellites bring the internet to millions of people in rural areas, including students who "
         "otherwise couldn't study online. Limiting them would hurt the people who need them most.")
MODEL_POST = (
    "Chloe and Rafael both make good points, but I think the number of satellites matters less than what happens to "
    "them at the end. A company that launches thousands of satellites should be required to prove that every one of "
    "them can be removed safely. If a satellite fails and becomes obsolete, the company must pay to dispose of it, "
    "rather than leaving it to drift for decades. In other words, companies wouldn't have to stop launching "
    "satellites, but they would have to take full responsibility for them. Admittedly, these rules would make "
    "internet service more expensive. However, they would protect orbit for everyone, including the students in "
    "rural areas that Rafael mentions."
)
MODEL_WHY = ("Why it scores well: a new idea (responsibility for disposal, not limits) instead of simply choosing "
             "Chloe or Rafael; four obligation structures (<i>should be required to, must pay, wouldn't have to, "
             "would have to</i>); a concession (<i>Admittedly… However</i>); lesson terms (<i>obsolete, dispose "
             "of</i>).")

EMAIL = ("You read that a satellite company plans to launch 2,000 new satellites next year, and you are worried about "
         "space debris. Write an email to the company's customer relations manager, Mr. Clarke. In your email:",
         ["explain why you are writing",
          "ask what the company will do with satellites that stop working",
          "suggest one rule the company should follow"],
         "Mr. Clarke, Customer Relations")

TOPIC_ROW = "Space debris: why is the space around Earth getting dangerously crowded, and who should clean it up?"
GRAMMAR_ROW = ("Modals of obligation and necessity: <i>must, have to, had to, need to, be required to, should, don't "
               "have to, mustn't</i>")
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute space science lecture, summarize "
        "it in 60 seconds, use 10 topic words with correct collocations, talk about rules and responsibilities with "
        "modals of obligation, necessity and prohibition, and write a 100+ word academic discussion post in 10 minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = ("<i>have to</i> /ˈhæftə/, <i>had to</i> /ˈhættə/, and the silent first <i>t</i> in <i>mustn't</i> "
                "/ˈmʌsənt/")
HW_SETUP = ("Elicit formal language for expressing concern (<i>I am writing to express my concern about…</i>) and one "
            "rule a satellite company could follow.")

LECTURE_TITLE = "Traffic Jam in Orbit"
SPEAKER = "Professor (female), introductory space science class."
LECTURE_START = "Okay, let's get going."
SECOND_HALF = ("weapons tests, rules and clean-up", "Some debris is created deliberately.")
LECTURE = [
    "Okay, let's get going. When you use a map on your phone, check the weather or watch the news, you're probably "
    "relying on satellites. There are now more than ten thousand working satellites around the Earth, and their "
    "number is growing faster than ever. But they share their orbits with something much less useful: space debris.",
    "Space debris means human-made objects in orbit that no longer serve any purpose: dead satellites, used rocket "
    "stages, fragments from explosions, even a glove that an astronaut lost in 1965. Agencies currently track more "
    "than thirty thousand pieces larger than about ten centimeters, and scientists estimate that there are around a "
    "million pieces between one and ten centimeters.",
    "Why worry about something so small? Speed. In low Earth orbit, objects travel at around twenty-eight thousand "
    "kilometers an hour, many times faster than a bullet. At that speed, even a fragment the size of a marble can "
    "destroy a satellite. The International Space Station has had to change its orbit more than thirty times to "
    "avoid debris.",
    "And debris doesn't go away quickly. How long it stays up depends on its altitude. Below about five hundred "
    "kilometers, the thin upper atmosphere slowly drags objects down, and most of them burn up within a few years. "
    "But at eight hundred kilometers, a dead satellite can stay in orbit for a century or more. So every piece we "
    "leave up there becomes a problem for our grandchildren.",
    "The biggest fear has a name: the Kessler syndrome. In 1978, a NASA scientist named Donald Kessler warned that if "
    "orbits became crowded enough, one collision could create fragments that cause more collisions, in a cascade that "
    "could make some orbits unusable for generations.",
    "We've already seen how quickly this can happen. In 2009, an American communications satellite, Iridium 33, "
    "collided with an old Russian military satellite, Kosmos 2251, over Siberia. It was the first accidental "
    "collision between two whole satellites, and it created about two thousand trackable fragments, many of which "
    "are still in orbit.",
    "Some debris is created deliberately. In 2007, China destroyed one of its own old weather satellites with a "
    "missile, producing more than three thousand trackable pieces, the worst single debris event in history. In "
    "2021, Russia did the same with an old satellite. Astronauts had to shelter in their spacecraft while the station "
    "passed through the cloud. In my view, countries mustn't carry out these tests again.",
    "So what are the rules? Surprisingly few. The Outer Space Treaty of 1967 says that countries are liable for "
    "damage caused by objects they launch. However, under international law, operators don't have to remove their "
    "old satellites. National rules are slowly changing. In the United States, companies must now bring low "
    "satellites down within five years after their missions end. The old guideline was twenty-five years.",
    "What about cleaning up? Several companies are testing technologies: nets, harpoons, robotic arms, and magnetic "
    "plates that a servicing spacecraft can grab. In 2024, a Japanese spacecraft approached an old rocket stage to "
    "within about fifteen meters and photographed it, an important step toward capturing it. But each mission removes "
    "one object, and each costs millions of dollars.",
    "So here's my conclusion. Clean-up technology is promising, but it can't keep up with the rate at which we're "
    "adding objects. We need to stop creating new debris before we can clean up the old. That means stricter rules, "
    "shorter deadlines and international agreement, because orbit is a shared resource, and every country loses if "
    "it becomes unusable.",
]
SUMMARY_MODEL = (
    "The lecture was about space debris: human-made objects in orbit that no longer serve a purpose, like dead "
    "satellites and fragments. More than thirty thousand large pieces are tracked, and because they travel at around "
    "twenty-eight thousand kilometers an hour, even small pieces are dangerous. Donald Kessler warned in 1978 that "
    "collisions could cause a cascade of more collisions. In 2009, two satellites collided and created about two "
    "thousand fragments, and weapons tests by China and Russia created even more. Under international law, operators "
    "don't have to remove old satellites, although the United States now has a five-year rule. Clean-up technology is "
    "promising but slow, so she concluded that we must stop creating new debris first."
)
REPEAT = [
    "Orbit is a shared resource.",
    "Even tiny fragments are dangerous.",
    "The space station had to change its orbit.",
    "Objects travel at around twenty-eight thousand kilometers an hour.",
    "Under international law, operators don't have to remove their old satellites.",
    "Companies must now bring low satellites down within five years.",
    "We need to stop creating new debris before we can clean up the old.",
]

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why):
    return {"q": q, "a": a, "p": p, "quote": quote, "why": why}


READ_TITLE = "Watching the Sky"
READ_SUB = "How satellite operators track debris and avoid collisions"
READ = [
    ("A", "Every day, thousands of satellites travel through a crowded region of space, and every day their operators "
          "must decide whether any of them is in danger. Avoiding a collision begins with knowing where everything "
          "is. The United States Space Force runs a global network of radars and telescopes that track objects "
          "larger than about ten centimeters, and it publishes much of this information so that satellite operators "
          "around the world can use it. Private companies have also built their own radar stations, selling more "
          "detailed tracking data to customers who need greater accuracy than the free service provides." " Some operators also share the positions of their own satellites, which they know more precisely "
          "than radar can measure them."),
    ("B", "Tracking data is never perfect. An object's position is measured, then predicted forward in time using "
          "models of its orbit, and small uncertainties grow as the prediction extends further into the future. "
          "Changes in solar activity make the problem harder: when the Sun is active, the upper atmosphere expands "
          "and slows objects in low orbits by amounts that are difficult to predict. For this reason, operators "
          "speak not of whether two objects will collide but of the probability that they will. A prediction for "
          "tomorrow is far more reliable than one for next week."),
    ("C", "When computers predict that two objects will pass close to each other, a warning called a conjunction "
          "message is sent to the satellite's operator. Most such warnings require no action. If the calculated "
          "probability of collision is higher than a chosen limit, often around one in ten thousand, the operator "
          "may decide to fire the satellite's engines and move it slightly. After the maneuver, the satellite's new "
          "orbit is measured again to make sure that the change has not created a new risk with another object. "
          "The whole process may take only a few hours."),
    ("D", "The number of maneuvers is rising sharply. SpaceX, which operates by far the largest group of satellites, "
          "reported that its Starlink satellites carried out around 50,000 avoidance maneuvers in a single six-month "
          "period ending in 2024, and the number had roughly doubled every six months for several years. Each "
          "maneuver uses a little fuel, shortening the satellite's working life, and each one must be coordinated so "
          "that two operators do not move their satellites into each other's path. Smaller operators, with fewer "
          "staff, can find this workload hard to manage." " Some have begun to use automated software that plans maneuvers without human input."),
    ("E", "Coordination is a growing problem because there is no single traffic authority for space. Operators "
          "exchange information by email or through shared websites, and agreements about who should move are often "
          "made case by case. In 2019, the European Space Agency moved one of its research satellites after it was "
          "unable to agree a plan with SpaceX in time, partly because of a communication failure. Many experts argue "
          "that space now needs rules similar to those that govern air traffic, including clear rights of way." " So far, however, countries have been reluctant to give any international body that kind of authority."),
    ("F", "Removing old objects would reduce the pressure on everyone. In 2024, a Japanese spacecraft built by the "
          "company Astroscale approached an abandoned rocket stage and photographed it from close range, an "
          "important step toward one day capturing such objects. The European Space Agency is also planning a "
          "removal mission." " Capturing an object that is tumbling unpredictably through space is extremely difficult, and no "
          "mission has yet done it. However, each mission can deal with only one object at a time, and with thousands of "
          "large pieces of debris in orbit, removal alone cannot solve the problem without better traffic "
          "management."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("The US Space Force shares much of its tracking data with operators in other countries.", "TRUE"),
     "items": [
         I("The US tracking network can follow objects as small as one centimeter.", "FALSE", "A",
           "track objects larger than about ten centimeters",
           "The limit is about ten centimeters, so one-centimeter objects are too small."),
         I("Private tracking companies charge customers for their data.", "TRUE", "A",
           "selling more detailed tracking data to customers", "<i>Selling</i> = charging for it."),
         I("When the Sun is active, objects in low orbits move faster than usual.", "FALSE", "B",
           "the upper atmosphere expands and slows objects in low orbits",
           "Solar activity <i>slows</i> objects, the opposite of the statement."),
         I("Starlink satellites are designed to last longer than other satellites.", "NOT GIVEN", "D",
           "Each maneuver uses a little fuel, shortening the satellite's working life",
           "We learn that maneuvers shorten a satellite's life, but nothing compares Starlink's design with others."),
         I("The European research satellite moved in 2019 was later damaged by debris.", "NOT GIVEN", "E",
           "the European Space Agency moved one of its research satellites",
           "The passage describes the maneuver, not what happened to the satellite afterward."),
     ]},
    {"type": "flow", "title": "Avoiding a collision",
     "steps": ["Radars and {0} track objects larger than about ten centimeters.",
               "Each object's future position is predicted using models of its {1}.",
               "If two objects will pass close to each other, the operator receives a {2}.",
               "If the collision probability is higher than a chosen {3}, the satellite's engines are fired.",
               "The satellite's new orbit is {4} again to check for new risks."],
     "ex": "telescopes",
     "items": [
         I("", "orbit", "B", "using models of its orbit", "<i>Position</i> is what is predicted, not the model used."),
         I("", "conjunction message", "C", "a warning called a conjunction message",
           "<i>Warning</i> is the general word; the passage gives the technical name."),
         I("", "limit", "C", "higher than a chosen limit",
           "<i>One in ten thousand</i> is an example of the limit and is over the word limit."),
         I("", "measured", "C", "orbit is measured again", "<i>Predicted</i> refers to positions in B, not this check."),
     ]},
    {"type": "matchinfo",
     "ex": ("a mention of companies selling information", "A"),
     "items": [
         I("the reason predictions become less reliable over time", "B", "B",
           "small uncertainties grow as the prediction extends further into the future",
           "C uses predictions but does not explain why they become less reliable."),
         I("a problem caused partly by a breakdown in communication", "E", "E", "partly because of a communication failure",
           "D mentions coordination, but no failure."),
         I("a negative effect of avoidance maneuvers on satellites", "D", "D",
           "shortening the satellite's working life", "C describes maneuvers without any cost to the satellite."),
         I("a limitation of missions designed to remove debris", "F", "F",
           "each mission can deal with only one object at a time", "Only F discusses removal missions."),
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
COVER = {'about': 'Since the first satellite was launched in 1957, thousands of objects have been sent into orbit. Many are still there long after they stopped working, along with millions of fragments from explosions and collisions. This space debris travels many times faster than a bullet, so even a small piece can destroy a satellite. As more satellites are launched every year, the risk keeps growing. In this lesson you will explore how serious the problem is, who is responsible, and how we might clean up space.', 'facts': [('The lost tool bag', 'In 2008, an astronaut lost a tool bag during a spacewalk. It orbited Earth for months and could be seen from the ground with binoculars.', 'NASA reports on STS-126 spacewalk, November 2008.'),
    ('Still up there', 'Vanguard 1, launched by the United States in 1958, is the oldest human-made object still in orbit.', 'NASA and US Naval Research Laboratory.'),
    ('A fine for littering', 'When the Skylab space station fell on Western Australia in 1979, the local council jokingly fined NASA $400 for littering.', 'Shire of Esperance records, widely reported.'),
    ('Hit by debris', 'In 1997, Lottie Williams of Oklahoma was lightly touched by a falling piece of a rocket. She is the only person known to have been hit by space debris, and she was not hurt.', 'NASA and news reports, 1997.')], 'words': [('debris', 'n.', '/dəˈbriː/', 'broken pieces left after something has been destroyed', 'Workers cleared the debris after the storm.'),
    ('maneuver', 'n.', '/məˈnuː.vɚ/', 'a careful movement to change position or direction', 'The pilot made a quick maneuver to avoid the bird.'),
    ('radar', 'n.', '/ˈreɪ.dɑːr/', 'a system that finds objects using radio waves', 'The ship appeared on the radar screen.'),
    ('harpoon', 'n.', '/hɑːrˈpuːn/', 'a long spear with a rope, fired to catch something', 'Old whaling ships used harpoons.'),
    ('tumble', 'v.', '/ˈtʌm.bəl/', 'to fall or turn over in an uncontrolled way', 'The rocks tumbled down the hill.'),
    ('robotic', 'adj.', '/roʊˈbɑː.t̬ɪk/', 'done or worked by a robot', 'The factory uses a robotic arm to lift boxes.'),
    ('uncertainty', 'n.', '/ʌnˈsɝː.tən.ti/', 'a situation where something is not known for sure', 'There is still uncertainty about the final cost.'),
    ('workload', 'n.', '/ˈwɝːk.loʊd/', 'the amount of work a person or group has to do', 'Her workload doubled when her colleague left.')], 'think': ['How many things in your daily life depend on satellites? Make a quick list.', 'Who should pay to clean up space: the countries, the companies, or everyone?']}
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
