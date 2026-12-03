"""The Placebo Effect — how can a treatment with no active ingredient work? — Advanced (B2+/C1) TOEFL + IELTS reading lesson.

Builds:
  advanced/Placebo_Effect_Student_Pack.pdf
  advanced/Placebo_Effect_Teacher_Guide.pdf

Run from the repo root:  python3 src/advanced/placebo_effect.py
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

SLUG = "Placebo_Effect"
TOPIC = FOOT_TOPIC = "The Placebo Effect"
GUIDE_KIND = "Teacher's Guide"
LEDE = "Advanced TOEFL lesson — how can a treatment with no active ingredient make people feel better?"

INTERVIEW = [
    "When you have a headache or a cold, what do you usually do to feel better? Why?",
    "Have you ever felt better simply because you expected to? Describe what happened.",
    "Some people trust traditional or home remedies more than modern medicine. What do you think of this?",
    "Should doctors always tell patients the complete truth, even when the news is bad? Why or why not?",
    "Many people search for their symptoms online before seeing a doctor. Is this a good idea? Why?",
]
SHORT_QS = "1, 2 and 4"

VOCAB = [
    ("inert (substance)", "d"), ("skeptical", "g"), ("alleviate", "a"), ("sham (surgery)", "j"),
    ("subjective", "c"), ("deceive", "h"), ("trigger", "b"), ("side effect", "i"),
    ("genuine", "e"), ("controlled trial", "f"),
]
DEFS = {
    "a": "to make pain or a problem less severe",
    "b": "to cause something to start",
    "c": "based on personal feelings, not on facts that can be measured",
    "d": "having no active chemical effect",
    "e": "real; exactly what it appears to be",
    "f": "a study that compares people who get a treatment with people who do not",
    "g": "having doubts that something is true",
    "h": "to make someone believe something that is not true",
    "i": "an unwanted extra result of a medicine",
    "j": "fake, but made to look real",
}
EX0 = ("placebo", "a substance with no medical effect, given as if it were a real medicine")
BOX = ["inert", "skeptical", "alleviate", "sham", "subjective", "deceive", "trigger", "side effect",
       "genuine", "controlled trial"]
STRUCK = "skeptical"
EX2B = "Example: Many doctors are <b>skeptical</b> about miracle cures sold online."
PARA = (
    "A placebo pill contains only an {1} substance, such as sugar, yet it can {2} pain and help many patients "
    "feel better. To test a new drug fairly, scientists run a {3}, in which one group receives the real medicine "
    "and another receives the placebo. In some studies, patients even receive {4} surgery: the surgeon makes small "
    "cuts but does not perform the real operation. Placebos work best on {5} symptoms such as pain or tiredness, "
    "which patients describe from their own experience. Expectations matter in the other direction too: simply "
    "reading about a possible {6} can {7} headaches or nausea. For doctors, the big ethical problem is that giving "
    "a placebo usually means they have to {8} the patient. However, some research suggests that the benefit can "
    "be {9} even when patients know they are taking a placebo."
)
PARA_KEY = ["inert", "alleviate", "controlled trial", "sham", "subjective", "side effect", "trigger",
            "deceive", "genuine"]
KEY2B_WHY = ('2 vs 7: <i>alleviate</i> pain helps patients ("yet… help patients feel better"); <i>trigger</i> '
             'headaches is the negative direction ("in the other direction too"). 4: <i>sham</i> surgery means the '
             "real operation is not performed.")
PRON = ("<i>placebo</i> /pləˈsiboʊ/, <i>alleviate</i> /əˈliviˌeɪt/, <i>skeptical</i> /ˈskɛptɪkəl/, "
        "<i>subjective</i> /səbˈdʒɛktɪv/")
CLUE = ('Point out the clues that decide each gap: <i>an ___ substance, such as sugar</i> needs an adjective meaning '
        '"no chemical effect" (inert); <i>run a ___, in which one group…</i> needs a noun for a type of study '
        "(controlled trial).")

PRE_Q = "Before you listen. Why might a pill with no medicine in it make someone feel better? Write two ideas."
NOTES_EX = ("Definition", "real improvement after a treatment with no active <b>ingredient</b>")
NOTES = [
    ("The word", "placebo = Latin for \"I shall @1\""),
    ("Henry Beecher", "World War Two: morphine ran out → a nurse injected salt @2<br>"
     "critics: much of the effect is simply natural @3"),
    ("Mechanism 1: expectation", "we worry less, and @4 itself makes pain feel worse"),
    ("Mechanism 2: chemistry", "late 1970s study: patients who had just had @5 surgery"),
    ("Details matter", "two pills work better than one; @6 work better than pills"),
    ("Surgery", "2002 study: patients with @7 pain"),
    ("Nocebo effect", "doctors face a real @8"),
    ("Ethics", "about @9 of American doctors admitted prescribing treatments for their psychological effect<br>"
     "2010: patients given @10 pills and told exactly what they were"),
]
LISTEN_KEY = [
    ("please", "the word placebo comes from Latin and means \"I shall please\""),
    ("water", "a nurse injected wounded soldiers with salt water instead"),
    ("recovery", "much of the effect is simply natural recovery"),
    ("anxiety", "anxiety itself makes pain feel worse"),
    ("dental", "patients who'd just had dental surgery"),
    ("injections", "injections tend to work better than pills"),
    ("knee", "patients with knee pain were divided into groups"),
    ("dilemma", "doctors face a real dilemma"),
    ("half", "about half admitted prescribing treatments such as vitamins"),
    ("sugar", "they gave patients with irritable bowel syndrome sugar pills"),
]
QS = [
    ("What is the lecture mainly about?",
     ["Why sugar pills should replace painkillers",
      "The history of anesthesia",
      "How and why placebos work, and the ethical questions they raise",
      "How drug companies design clinical trials"]),
    ("What did Henry Beecher claim in 1955?",
     ["About a third of patients improved on a placebo alone.",
      "Salt water is as effective as morphine.",
      "Placebos work only on soldiers.",
      "Most illnesses get better without treatment."]),
    ("Why does the professor mention Pavlov's dogs?",
     ["To show that animals respond to placebos better than humans",
      "To explain how a learned response can be triggered by taking a pill",
      "To describe an early experiment with painkillers",
      "To criticize research on animals"]),
    ("What happened when patients in the dental study received naloxone?",
     ["Their pain disappeared completely.",
      "They needed less surgery.",
      "The placebo stopped reducing their pain.",
      "They produced more endorphins."]),
    ("What can be inferred from the dental study?",
     ["Placebo pain relief involves real chemical changes in the brain.",
      "Dental pain cannot be treated with medicine.",
      "Naloxone is a type of placebo.",
      "The patients imagined their pain from the start."]),
    ("In the experiment with electric shocks, which pill reduced pain for more people?",
     ["The pill described as discounted to ten cents",
      "The pill that was given by injection",
      "The pill that was taken twice",
      "The pill described as costing $2.50"]),
    ("What did the 2002 knee surgery study find?",
     ["The real operation worked much better after two years.",
      "Patients who had sham surgery improved as much as those who had the real operation.",
      "Most patients refused sham surgery.",
      "Knee pain disappeared without any treatment."]),
    ("According to the professor, what is the nocebo effect?",
     ["Feeling worse because you expect a treatment to harm you",
      "Recovering naturally without treatment",
      "Being given a placebo without knowing it",
      "A side effect caused by the chemicals in an inert pill"]),
    ("What is the professor's view of open-label placebos?",
     ["They have been proven to cure irritable bowel syndrome.",
      "They are unethical because patients are deceived.",
      "They are promising, but the evidence comes from small studies.",
      "They work only when the pills are expensive."]),
    ("According to the professor, what do placebos NOT do?",
     ["Reduce pain", "Reduce nausea", "Reduce tiredness", "Shrink tumors or cure infections"]),
]
KEY_3D = ["c", "a", "b", "c", "a", "d", "b", "a", "c", "d"]
WHY_3D = [
    ("Main idea", "a is never recommended; b and d are only mentioned briefly."),
    ("Detail", "b overstates the soldier story; c is not stated; d is the critics' point, not Beecher's."),
    ("Purpose", "Pavlov illustrates conditioning: swallowing a pill can trigger a learned response."),
    ("Detail", "Naloxone blocks endorphins, so the placebo stopped working; a and d are the opposite."),
    ("Inference", "If blocking endorphins stops the effect, the placebo must work through real brain chemistry. d "
                  'contradicts "the effect wasn\'t imaginary at all."'),
    ("Detail", "The $2.50 pill helped more people; injections (b) and two pills (c) come from other studies."),
    ("Detail", "Both groups reported the same improvement; a contradicts this; c and d are not mentioned."),
    ("Detail", "Nocebo is expectation in the negative direction; c is an ordinary placebo; an inert pill has no "
               "active chemicals (d)."),
    ("Attitude", '"The results are promising, but the studies have been small." Patients are told the truth, so b is '
                 "wrong, and a is too strong."),
    ("Detail (NOT)", "Pain, nausea and tiredness are what placebos help; they don't shrink tumors or cure infections."),
]
MAIN_IDEA = ("Placebos can produce real improvement, mainly in symptoms like pain, through expectation and brain "
             "chemistry, which raises ethical questions that open-label placebos may help to solve.")

SPEAK_TITLE = "Hospital ethics committee"
SUMMARY_COVER = ("what a placebo is, the two mechanisms behind the effect, the nocebo effect, open-label placebos, "
                 "and the professor's conclusion.")
HOW_TITLE = "How the committee works"
HOW_STEPS = [
    "Read the situation below. Your teacher gives you ONE card.",
    "<b>Members:</b> read your card and plan a 1-minute statement (2 min). <b>Chair:</b> plan your questions.",
    "Each member gives a 1-minute statement. Use your strengths and answer the criticism before anyone else says it.",
    "Open discussion: the Chair asks hard questions and members respond to each other.",
    "The Chair announces ONE decision and explains it in 30 seconds.",
]
EX_PITCH = ("Example opening: The main reason to approve this trial is that <b>early studies suggest open-label "
            "placebos reduce pain</b>. Critics argue that <b>the studies are small</b>, and that is exactly why we "
            "need this trial.")
SITUATION = ("A hospital pain clinic wants to run a six-month trial: patients with chronic back pain would be "
             "offered honest, open-label placebo pills alongside their normal care. The ethics committee must decide "
             "today: approve the trial, approve it with conditions, or reject it.")
CARD_LABELS = ("Your strengths", "Expect criticism")
CARDS = [
    ("Member", "Pain specialist: approve",
     "open-label placebos helped patients in early studies; they are cheap, have almost no side effects and could "
     "reduce the use of addictive painkillers.",
     "the studies so far are small, and some patients may expect a miracle."),
    ("Member", "Patient advocate: approve with conditions",
     "patients deserve new options, but only with full information, the right to leave at any time and no change "
     "to their normal treatment.",
     "too many conditions could make the trial slow and expensive."),
    ("Member", "Hospital lawyer: reject",
     'if a patient gets worse, the hospital could be sued for offering "fake" medicine, and its reputation could '
     "suffer.",
     "the patients are told the truth, so where exactly is the legal problem?"),
    ("Member", "Pharmacist: reject",
     "money and staff time should go to tested medicines; a placebo may delay real treatment for some patients.",
     "many approved painkillers have serious side effects and work only a little better than a placebo."),
    ("Member", "Medical ethicist: approve if fully honest",
     "an open-label placebo involves no deception, so it respects patients' right to decide, and the trial will "
     "produce useful evidence.",
     "patients may still misunderstand what a placebo is, even after it is explained."),
]
CHAIR = ("Chair", "Committee Chair",
         "give each member 1 minute, then ask hard questions: Could any patient be harmed? Are patients truly "
         "informed? What will we learn?",
         "At the end, announce ONE decision (approve, approve with conditions, or reject) and explain it in 30 "
         "seconds.")
USEFUL = ("Research suggests that… / Critics argue that… / I'd like to point out that… / I accept that…, but… / "
          "On balance, …")
STAGE4 = [
    'Committee set-up (2 min): groups of up to six. Read the five "How the committee works" steps and the example '
    "opening aloud. Hand out the role cards: five members (Pain specialist, Patient advocate, Hospital lawyer, "
    "Pharmacist, Medical ethicist) and one Committee Chair. With smaller groups, leave out the Pharmacist first, "
    "then the Patient advocate.",
    "Prep (2 min): members read their card and prepare a 1-minute statement. The Chair prepares questions.",
    "Meeting (7 min): each member gives a statement (1 min), then open discussion. The Chair must announce one "
    "decision and justify it in 30 seconds.",
    "Feedback (1 min): each Chair announces the decision and the deciding reason.",
]

GRAM_TITLE = GRAM_SHORT = "Reporting verbs"
DISC_PROMPT = "Discovery. Underline the reporting verb in each sentence and the word or form that follows it."
DISC_EX = "Example: The doctor <b>explained that</b> the pill was harmless."
DISCOVERY = [
    "He claimed that about a third of patients improved on a placebo alone.",
    "Later researchers questioned whether his numbers were reliable.",
    "Some critics argue that much of the effect is simply natural recovery.",
    "The researchers concluded that the surgery itself offered no extra benefit.",
    "Patients who were warned about side effects reported more of them.",
    "Many doctors deny using placebos, but surveys suggest otherwise.",
]
GT_HEAD = ["Pattern", "Common reporting verbs"]
GT_ROWS = [
    ["verb + <b>that</b> + clause", "<b>claim</b> (doubt), <b>argue, suggest, conclude, admit, deny</b>"],
    ["verb + object + <b>(not) to</b> + verb", "<b>warn, advise, urge, encourage, tell</b> (sb)"],
    ["verb + <b>-ing</b>", "<b>deny, admit, suggest, recommend</b> (no object)"],
    ["verb + object + preposition", "<b>warn</b> sb <b>about</b>, <b>accuse</b> sb <b>of</b>, <b>blame</b> sb <b>for</b>"],
    ["verb + <b>whether</b> / wh- + clause", "<b>question, ask, wonder, explain</b>"],
]
PARTB_PROMPT = "Report each statement with the verb in brackets. Change tenses and pronouns where needed."
PARTB_EX = ('Example: Dr. Ruiz: "The pill has no active ingredient." <i>(explain)</i> → <b>Dr. Ruiz explained that '
            "the pill had no active ingredient.</b>")
PARTB = [
    'Patient: "I didn\'t take the pills every day." <i>(admit)</i>',
    'Nurse to patient: "Don\'t stop the treatment suddenly." <i>(warn)</i>',
    'Researcher: "Our results prove that the drug works." <i>(claim)</i>',
    'Critic: "Was the study large enough?" <i>(question whether)</i>',
    'Doctor to patient: "You should try walking every day." <i>(recommend)</i>',
    'Company spokesperson: "We never hid the side effects." <i>(deny)</i>',
]
BUILD_EX = "Example: explained / the doctor / that / it was a placebo → <b>The doctor explained that it was a placebo.</b>"
BUILD = [
    "warned / not to / the doctor / me / skip doses",
    "denied / the company / the data / changing",
    "claimed / that / the pill / he / cured headaches",
    "whether / questioned / the critics / the results / were reliable",
    "advised / to rest / her / the nurse",
]
KEY_5A = [
    "<i>claimed that</i> (+ clause; suggests some doubt)",
    "<i>questioned whether</i> (+ clause)",
    "<i>argue that</i> (+ clause)",
    "<i>concluded that</i> (+ clause)",
    "<i>were warned about</i> (sb + about + noun)",
    "<i>deny using</i> (+ -ing); <i>suggest</i>",
]
KEY_5B = [
    "The patient admitted not taking the pills every day. / The patient admitted that she hadn't taken the pills "
    "every day.",
    "The nurse warned the patient not to stop the treatment suddenly.",
    "The researcher claimed that their results proved that the drug worked.",
    "The critic questioned whether the study was large enough.",
    "The doctor recommended walking every day. / The doctor recommended that the patient walk every day.",
    "The company denied hiding the side effects. / The company denied that it had hidden the side effects.",
]
KEY_5C = [
    "The doctor warned me not to skip doses.",
    "The company denied changing the data.",
    "He claimed that the pill cured headaches.",
    "The critics questioned whether the results were reliable.",
    "The nurse advised her to rest.",
]
STAGE5 = [
    "Discovery (5 min): students underline the reporting verbs and what follows them in the six lecture extracts in "
    "Part A.",
    'Concept check (3 min): ask "Does the professor fully trust Beecher\'s number? How do you know?" (<i>claimed</i> '
    "shows some doubt; <i>reported</i> or <i>stated</i> would be neutral.) Then go through the five patterns in the "
    "table and drill two common errors: <i>*suggested him to rest</i> → <i>suggested that he rest / suggested "
    "resting</i>; <i>*denied to change</i> → <i>denied changing</i>.",
    "Controlled practice (7 min): pairs report the six statements in Part B with the verb in brackets, changing "
    "tenses and pronouns where needed.",
]

PROF = ("Professor Adeyemi",
        'Many popular products, such as some herbal supplements and "immunity boosters," probably work mainly '
        "through the placebo effect. Some people say that if customers feel better, there is no harm in selling "
        "them. Others say that selling products with unproven claims is dishonest and should be banned. What do you "
        "think? Why?")
POST1 = ("Grace",
         "If a supplement makes someone feel better and it isn't dangerous, I don't see the problem. People spend "
         "money on lots of things that make them happy, like concerts or perfume. It's their choice.")
POST2 = ("Tomás",
         "I disagree. Companies claim these products cure things, and that's false advertising. Worse, someone might "
         "take a supplement instead of seeing a doctor and miss a serious illness.")
MODEL_POST = (
    "Grace and Tomás both raise important points, but I think the real issue is the label, not the product. "
    "Research suggests that the placebo effect can genuinely alleviate symptoms like pain and tiredness, so banning "
    "these products might take away something that helps people. However, companies should not be allowed to claim "
    "that a supplement cures a disease when controlled trials have shown that it does not. Admittedly, honest labels "
    "might reduce sales, since part of the effect depends on expectations. Yet studies of open-label placebos "
    "suggest that people can benefit even when they know the truth. In my view, governments should require clear "
    "labels stating what the evidence shows, rather than banning these products or allowing companies to deceive "
    "their customers."
)
MODEL_WHY = ("Why it scores well: a new idea (honest labels) instead of simply choosing Grace or Tomás; four "
             "Worksheet 6 structures (<i>suggests that, claim that, have shown that, suggest that</i>); a concession "
             "(<i>Admittedly… Yet</i>); lesson terms (<i>alleviate, controlled trials, deceive</i>).")

EMAIL = ("You took part in a three-week study at a local health clinic, and you have just learned that you were in "
         "the placebo group. Write an email to the study coordinator, Dr. Patel. In your email:",
         ["describe how you felt during the study",
          "ask one question about the results or what happens next",
          "say whether you would take part in another study, and why"],
         "Dr. Patel, Study Coordinator")

TOPIC_ROW = "The placebo effect: how can a treatment with no active ingredient make people feel better?"
GRAMMAR_ROW = ("Reporting verbs and their patterns: <i>claim / argue / conclude that…, warn sb (not) to…, deny / "
               "admit + -ing, question whether…, warn sb about…</i>")
AIMS = ("By the end of the lesson, students can complete notes on a 4-minute health psychology lecture, "
        "summarize it in 60 seconds, use 10 topic words with correct collocations, report what researchers and "
        "critics say with accurate reporting verb patterns, and write a 100+ word academic discussion post in 10 "
        "minutes.")
PREP_EXTRA = ""
REPEAT_WATCH = "the stress in <i>placebo</i> /pləˈsiboʊ/ and the linking in <i>concluded that</i>"
HW_SETUP = ("Elicit polite language for asking questions in writing (<i>I was wondering whether…, Could you let me "
            "know…</i>) and one feeling a participant might have on learning they got a placebo.")

LECTURE_TITLE = "The Power of Believing"
SPEAKER = "Professor (male), introductory health psychology class."
LECTURE_START = "Good morning, everyone."
SECOND_HALF = ("surgery, the nocebo effect and ethics", "The most dramatic example involves surgery.")
LECTURE = [
    "Good morning, everyone. Let me start with a question. If I gave you a pill made of nothing but sugar and told "
    "you it would stop your headache, would it work? For a surprising number of people, the answer is yes. Today "
    "we're looking at the placebo effect: real improvement after a treatment that has no active ingredient. The "
    'word placebo comes from Latin and means "I shall please."',
    "Modern interest in placebos is often traced to Henry Beecher, an American anesthesiologist. According to a "
    "story he often told, supplies of morphine ran out during World War Two, and a nurse injected wounded soldiers "
    "with salt water instead. Many of them reported less pain. In 1955, Beecher published a famous paper. He "
    "claimed that about a third of patients improved on a placebo alone. Later researchers questioned whether "
    "his numbers were reliable. Some critics argue that much of the effect is simply natural recovery. Many "
    "illnesses get better on their own. Still, the basic finding has held up, especially for pain.",
    "So how can a sugar pill do anything? The first mechanism is expectation. When we believe a treatment will "
    "help, we worry less, and anxiety itself makes pain feel worse. Conditioning plays a role too. If you've taken "
    "real painkillers many times, the simple act of swallowing a pill can trigger a response, a bit like Pavlov's "
    "dogs.",
    "The second mechanism is chemical, and this is where it gets interesting. In the late 1970s, researchers gave a "
    "placebo to patients who'd just had dental surgery, and many reported less pain. Then some patients were given "
    "a drug called naloxone, which blocks endorphins, the body's natural painkillers. The placebo stopped working. "
    "In other words, the belief had made the brain release its own pain relief. The effect wasn't imaginary at all.",
    "Details matter, too. In one experiment, volunteers received mild electric shocks and were given identical "
    "placebo pills. Half were told the pill cost two dollars and fifty cents; the other half were told it had been "
    "discounted to ten cents. The expensive pill reduced pain for more people. Other studies have found that two "
    "placebo pills tend to work better than one, and that injections tend to work better than pills.",
    "The most dramatic example involves surgery. In a 2002 study in the United States, patients with knee pain "
    "were divided into groups. Some received a common knee operation; others received sham surgery, in which the "
    "surgeon made small cuts in the skin but did nothing inside the knee. Two years later, both groups reported the "
    "same improvement. The researchers concluded that the surgery itself offered no extra benefit.",
    "Expectation works in the other direction, too. This is called the nocebo effect. In drug trials, patients who "
    "receive the placebo often report side effects, usually the ones they were told about. Patients who were warned "
    "about side effects reported more of them. So doctors face a real dilemma: they must inform patients honestly, "
    "but the warning itself can make people feel worse.",
    "Which brings us to ethics. Traditionally, a placebo only works if the patient is deceived. Many doctors deny "
    "using placebos, but surveys suggest otherwise. In one survey of American doctors, about half admitted "
    "prescribing treatments such as vitamins mainly for their psychological effect. Then, in 2010, a team led by "
    "Ted Kaptchuk at Harvard tried something unusual. They gave patients with irritable bowel syndrome sugar pills "
    "and told them exactly what they were. After three weeks, these patients still reported clearly greater "
    "improvement than a group who got no pills. These are called open-label placebos. The results are promising, "
    "but the studies have been small.",
    "So, what should we take from all this? Placebos are not magic. They don't shrink tumors or cure infections; "
    "they work mainly on symptoms we experience subjectively, such as pain, nausea and tiredness. But they show how "
    "deeply the brain and body are connected, and that the way a treatment is given, with care and attention, is "
    "part of the treatment.",
]
SUMMARY_MODEL = (
    "The lecture was about the placebo effect, which is real improvement after a treatment with no active "
    "ingredient. The professor described Henry Beecher's 1955 claim that about a third of patients improve on a "
    "placebo, although critics say some of this is natural recovery. He gave two mechanisms: expectation, including "
    "conditioning, and brain chemistry, since blocking endorphins stopped a placebo from reducing pain. Details like "
    "price matter too, and in one study, sham knee surgery worked as well as the real operation. Negative "
    "expectations can cause a nocebo effect. Finally, open-label placebos seem to work even when patients know the "
    "truth. He concluded that placebos aren't magic, but they show how closely the brain and body are connected."
)
REPEAT = [
    "Placebos aren't magic.",
    "The pill was completely inert.",
    "Many illnesses get better on their own.",
    "The expensive pill reduced pain for more people.",
    "Patients who were warned about side effects reported more of them.",
    "The researchers concluded that the surgery itself offered no extra benefit.",
    "The way a treatment is given, with care and attention, is part of the treatment.",
]

# ── Reading passage (Worksheet 3) ──
def I(q, a, p, quote, why, opts=None):
    d = {"q": q, "a": a, "p": p, "quote": quote, "why": why}
    if opts:
        d["opts"] = opts
    return d


READ_TITLE = "The Trouble with Sugar Pills"
READ_SUB = "Why placebos make life difficult for drug developers"
READ = [
    ("A", "Every new medicine must prove that it works better than nothing. In practice, nothing usually means a "
          "placebo: a pill or injection that looks identical to the real treatment but contains no active "
          "ingredient. In a randomized controlled trial, patients are assigned by chance to receive either the drug "
          "or the placebo, and ideally neither they nor their doctors know which. Only if the drug group improves "
          "significantly more than the placebo group is the medicine considered effective." " Without such a comparison, it would be impossible to tell whether patients improved because of the "
          "drug, because of their expectations, or simply because many illnesses get better on their own. This design, now "
          "standard around the world, was developed largely in the middle of the twentieth century."),
    ("B", "The design works well when placebo responses are small. For some conditions, however, they are large and "
          "appear to be growing. In 2015, a team led by researchers at McGill University in Canada analyzed 84 "
          "trials of drugs for chronic nerve pain carried out between 1990 and 2013. They found that the pain relief "
          "reported by patients taking placebos had increased considerably over that period, but only in trials "
          "conducted in the United States. In trials elsewhere, the placebo response stayed roughly the same." " Pain is a particularly difficult condition to study in this way, because it is measured mainly by what "
          "patients themselves report."),
    ("C", "Nobody is entirely sure why. One explanation points to the trials themselves. American trials have become "
          "longer, larger and more expensive, and patients often receive a great deal of attention from medical "
          "staff. Some researchers suspect that this attention, together with high expectations created by "
          "television advertising for medicines, makes patients more likely to feel better whatever they receive. "
          "The United States is one of very few countries that allow drug companies to advertise prescription "
          "medicines directly to the public." " Others suggest that the people who join trials have changed, since many now respond to online "
          "advertisements and may be eager to report improvement."),
    ("D", "Rising placebo responses have real costs. When the placebo group improves a lot, the difference between it "
          "and the drug group shrinks, and promising medicines may fail their trials. Drug companies have tried "
          "several strategies in response, such as training staff to speak to patients in a neutral way, or first "
          "giving all volunteers a placebo for a short period and removing those who respond strongly before the "
          "main trial begins. Neither approach has fully solved the problem." " Some companies have also reduced the number of clinic visits during trials, hoping to lower "
          "expectations."),
    ("E", "Placebos can also cause harm, a phenomenon known as the nocebo effect. A clear example comes from statins, "
          "medicines widely prescribed to lower cholesterol. Many patients stop taking them because of muscle pain "
          "and other side effects. In a British study published in 2021, sixty volunteers who had stopped taking "
          "statins took statins, placebos and no tablets at all in different months, without knowing which was "
          "which. Around ninety percent of the symptoms they reported while taking statins also appeared when they "
          "took the placebo." " About half of the participants later decided to start taking statins again."),
    ("F", "Such findings have changed how some doctors talk to patients. If expectations can make people feel worse, "
          "then the way risks are described matters. Some researchers now argue that doctors should explain side "
          "effects honestly but without emphasizing them unnecessarily, and should remind patients that many "
          "symptoms are common even without medication. The placebo, once seen merely as a tool for testing drugs, "
          "has become a subject of research in its own right." " This does not mean hiding information, which would be unethical, but recognizing that the same "
          "facts can be presented in more or less alarming ways."),
]
RTASKS = [
    {"type": "tfng",
     "ex": ("In an ideal trial, doctors do not know which patients receive the placebo.", "TRUE"),
     "items": [
         I("The randomized controlled trial was developed mainly in the nineteenth century.", "FALSE", "A",
           "was developed largely in the middle of the twentieth century",
           "The passage gives the twentieth century, not the nineteenth."),
         I("The McGill team included researchers from several different countries.", "NOT GIVEN", "B",
           "a team led by researchers at McGill University in Canada",
           "We know who led the team, but not where its other members came from."),
         I("In trials outside the United States, placebo responses stayed roughly the same.", "TRUE", "B",
           "In trials elsewhere, the placebo response stayed roughly the same",
           "<i>Elsewhere</i> = outside the US. A direct paraphrase."),
         I("Most countries allow drug companies to advertise prescription medicines to the public.", "FALSE", "C",
           "one of very few countries that allow drug companies to advertise",
           "<i>Very few</i> countries allow it, so most do not."),
         I("The volunteers in the 2021 statin study were paid for taking part.", "NOT GIVEN", "E",
           "sixty volunteers who had stopped taking statins",
           "The passage describes the volunteers but never mentions payment."),
     ]},
    {"type": "mc",
     "ex": ("In a randomized controlled trial, patients are",
            ["chosen by their doctors.", "assigned by chance.", "told which treatment they receive.",
             "paid according to results."], "B"),
     "items": [
         I("What did the 2015 McGill study find?", "B", "B", "but only in trials conducted in the United States",
           "A is wrong: the rise was only in US trials. C and D (weaker drugs, more side effects) are not mentioned.",
           ["Placebo responses had increased in trials worldwide.",
            "Placebo responses had increased only in US trials.",
            "Drugs for nerve pain had become less effective.",
            "US patients reported more side effects than other patients."]),
         I("According to paragraph C, which factor may increase placebo responses in the US?", "C", "C",
           "high expectations created by television advertising for medicines",
           "A and B are the opposite of the passage (trials are more expensive and longer). D: trials are larger.",
           ["Cheaper medicines", "Shorter trials", "Television advertising for medicines",
            "Fewer patients in each trial"]),
         I("Why do some companies give all volunteers a placebo before the main trial?", "A", "D",
           "removing those who respond strongly before the main trial begins",
           "B, C and D are not given as reasons; the aim is to find and remove strong responders.",
           ["To find and remove people who respond strongly to placebos",
            "To check that the placebo is safe", "To reduce the cost of the trial",
            "To train staff to speak neutrally"]),
         I("What was the main finding of the 2021 statin study?", "D", "E",
           "Around ninety percent of the symptoms they reported while taking statins also appeared when they took the "
           "placebo",
           "A goes too far: symptoms still occurred. B and C (preference, cholesterol causing pain) are not mentioned.",
           ["Statins caused no symptoms at all.", "Patients preferred the placebo to statins.",
            "Muscle pain was caused by high cholesterol.",
            "Most symptoms reported on statins also appeared on the placebo."]),
     ]},
    {"type": "sentcomp",
     "ex": ("A placebo looks identical to the real treatment but contains no ___.", "active ingredient"),
     "items": [
         I("The McGill researchers analyzed trials of drugs for chronic ___.", "nerve pain", "B",
           "trials of drugs for chronic nerve pain",
           "<i>Pain</i> alone is incomplete; the trials were about nerve pain."),
         I("Some researchers think the ___ patients receive from medical staff can make them feel better.",
           "attention", "C", "this attention, together with high expectations",
           "<i>Expectations</i> come from advertising, not from staff."),
         I("When placebo responses are high, promising medicines may ___ their trials.", "fail", "D",
           "promising medicines may fail their trials", "<i>Shrinks</i> describes the difference, not the medicines."),
         I("Harm caused by negative expectations is known as the ___.", "nocebo effect", "E",
           "a phenomenon known as the nocebo effect",
           "<i>Placebo effect</i> is the positive version; <i>side effects</i> are the symptoms themselves."),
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
COVER = {'about': 'A placebo is a treatment with no active ingredient, such as a sugar pill. Surprisingly, people who take placebos often feel better, and their improvement can be measured. The opposite also happens: negative expectations can make people feel worse. Doctors and scientists have argued for decades about what this means for medicine. Is it ethical to give someone a fake treatment if it helps? In this lesson you will explore how the mind affects the body, and why placebos matter in testing new drugs.', 'facts': [('More pills, more effect', 'In a review of ulcer studies, patients who took placebo tablets four times a day healed more often than those who took them twice a day.', 'de Craen and colleagues, British Medical Journal, 1999.'),
    ('You get what you pay for', 'Volunteers told that a placebo cost $2.50 per pill reported more pain relief than those told it cost 10 cents.', 'Waber and colleagues, JAMA, 2008.'),
    ('The power of a brand', 'Headache sufferers reported more relief from tablets with a well-known brand name than from identical tablets without one.', 'Branthwaite and Cooper, British Medical Journal, 1981.'),
    ('Doctors use them too', 'In a US survey, about half of the doctors who replied said they regularly prescribed treatments mainly for their placebo effect.', 'Tilburt and colleagues, British Medical Journal, 2008.')], 'words': [('randomized', 'adj.', '/ˈræn.də.maɪzd/', 'arranged by chance, not by choice', 'Patients were placed in groups in a randomized way.'),
    ('injection', 'n.', '/ɪnˈdʒek.ʃən/', 'putting medicine into the body with a needle', 'The nurse gave him an injection in the arm.'),
    ('statin', 'n.', '/ˈstæt.ɪn/', 'a type of medicine that lowers cholesterol', 'His doctor prescribed a statin after the blood test.'),
    ('nausea', 'n.', '/ˈnɑː.zi.ə/', 'the feeling that you are going to vomit', 'Some travelers suffer from nausea on boats.'),
    ('painkiller', 'n.', '/ˈpeɪnˌkɪl.ɚ/', 'a medicine that reduces pain', 'She took a painkiller for her headache.'),
    ('unethical', 'adj.', '/ʌnˈeθ.ɪ.kəl/', 'morally wrong, especially in a job', 'It is unethical for doctors to lie to patients.'),
    ('morphine', 'n.', '/ˈmɔːr.fiːn/', 'a very strong drug used to stop severe pain', 'Morphine is only given in hospitals for serious pain.'),
    ('prescribe', 'v.', '/prɪˈskraɪb/', 'to say officially which medicine a patient should take', 'The doctor prescribed antibiotics for the infection.')], 'think': ["Have you ever felt better after a treatment that probably didn't do anything?", 'Should doctors ever give patients a placebo without telling them? Why or why not?']}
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
