---
name: israeli-bagrut-psychometric
description: Guide users through Israel's Bagrut matriculation exams and Psychometric entrance test (PET) system. Use when user asks about bagrut study units, psychometric scores, exam structure, university entrance requirements, sekhem calculation, or study planning. Covers the Bagrut grading formula (exam plus magen on each paper's own weights, 70/30 in most and 50/50 in most mathematics papers), PET scoring (200-800), NITE registration, test dates, and strategies for maximizing combined admission scores (sekhem). Prevents confusion between the many overlapping terms and formulas in the Israeli higher-education admissions process. Do NOT use for university-specific admission thresholds, post-secondary academic advising, or non-Israeli education systems.
license: MIT
allowed-tools: Bash(python:*) Read
compatibility: Requires Claude Code or compatible AI coding agent
---


# Israeli Bagrut & Psychometric Guide

## Legal notice

This is a free informational tool operating through an AI model. It explains the Bagrut and psychometric rules and computes averages and grades from the figures you enter. Its output is an orientation estimate only. It is not an official grade, not an admission decision, and it does not determine entitlement to a Bagrut certificate, to accommodations, or to any benefit. The binding calculation belongs to the Ministry of Education, to NITE, and to the institution, and each institution computes a sekhem on its own formula, revised annually. An AI model can err or present an incorrect figure, so verify every date, amount and condition against the official source. This tool is not a substitute for advice that takes account of an individual's own circumstances and needs.


## Instructions

### Step 1: Identify the User's Goal

Work out which of four things the user needs: Bagrut planning, psychometric preparation, university admissions, or grade calculations. Ask if it is unclear.

### Step 2: Bagrut (Matriculation) Exam System

The Bagrut (בגרות) is the Ministry of Education's national matriculation exam system, taken in grades 10-12.

#### Bagrut Grade Formula

For a school student, this gives the grade of **one exam paper (questionnaire)**, not always of the whole subject:

**Questionnaire grade** = (Exam Score x exam weight) + (Magen Score x magen weight)

**The weights belong to the paper. Ask which one it is:**

| Paper | Exam | Magen (school's annual grade) |
|-----------|--------|-------------|
| Most papers, such as English, physics, chemistry, biology | 70% | 30% |
| **Mathematics** 35371, 35372, 35471, 35472, 35571, 35572 | **50%** | **50%** |
| Extended civics 34371 and 34361, most technological projects | 50% | 50% |
| Computer science 899271 and a few technological papers | 60% | 40% |

Look up any other paper in the Ministry's questionnaire booklet (Reference Links). Some papers have no annual grade, such as mathematics 35172, and there the exam is 100%.

#### Which Session Was It?

**Then ask when the exam was sat.** Wartime reliefs changed the weights for school pupils, by session:

| Session | Weights |
|---|---|
| Winter 2025 | Only for pupils in a relief circle (ask the school): 70/30 became 50/50; 50/50 became 40% exam, 60% magen. Others: regular weights |
| Summer 2025 | Special rules. Ask the school |
| Winter 2026 | Not known to us. Ask the school |
| Summer 2026 | 70/30 became **60/40 only if the magen is higher than the exam grade**; mathematics 40% exam, 60% magen if that is better. Some pupils also got points added or a grade from the school |
| תשפ"ז (winter and summer 2027) | No change: the reliefs applied to תשפ"ו only |

Conditions, circles, exclusions and sources are in `references/bagrut-paper-weights.md`. For a session not listed, ask for the circular.

Before calling a grade final, ask the school two things:

- **How many papers does the subject have?** Mathematics, English and physics have more than one, as do Bible and oral law in state-religious schools and Hebrew in Arab and Druze schools (circular 0230). Compute each, then combine them on the Ministry's weights: in mathematics 60/40 at 5 units, 65/35 at 4, and 25/35/40 at 3.
- **Is part of it graded only by the school?** That part is usually 30%, and the examined part is 70%. With one 70/30 paper that makes **49% exam, 21% magen, 30% school-only**. In English one module is graded by the school alone. The flexible humanities scheme has **no magen**: 35% exam, 35% two online tasks, 30% school-only (50/20/30 in 1-unit subjects).

**External examinees have no magen.** Their subject grade is built from the exam scores alone, on the weights of the papers they sit (one 100% paper, or 60/40, 70/30 and similar). On a re-sit of the same questionnaire the highest score counts. On a change of level (say from 3 to 4 units), the grade at the last level decides.

#### Study Units (יחידות לימוד)

Each subject is studied at 1 to 5 units; 5 is advanced, and competitive programmes ask for it. **The Technion, TAU, HUJI and BGU require English at 4 units or more**, though 3 are enough for the certificate. Exceptions are in the admission guide.

**Minimum requirements for a Bagrut certificate:**
- **Ask the sector first: the compulsory subjects differ, not only the unit counts.** Arab and Druze schools require Arabic and Hebrew (3 units each) and a heritage subject, not Bible or Hebrew literature; state-religious and charedi schools add oral law or Judaism. The table by sector is in `references/bagrut-subjects-and-units.md`.
- Minimum total: 21 study units, including at least one subject at the 5-unit (moogbar) level. **English at 5 units does not satisfy this requirement**: the Ministry excludes it, so the student needs another 5-unit subject. External examinees on the state-religious and charedi tracks need **22** units.
- Passing grade: 55. See the compensation rule below for what happens when a grade falls short.
- Core units by sector: mamlachti 16, mamlachti-dati 20, atzmai/charedi 20, Arab 17, Druze 17.
- **Social involvement (מעורבות חברתית) is a condition of the certificate, not a grade.** A 180-hour programme across grades 10-12, recorded as a code from 1 to 4, not a mark. **Code 1 means no certificate at all**, however good the exam results.
- Other school-assessed conditions: introduction to sciences (exempt with two different 5-unit science subjects), two general-education subjects, and physical education.

#### Failing Grades and the Compensation Rule (כלל השיפוי)

Three separate reliefs, routinely confused:

- **One failing grade of 45-54** still leaves the student eligible, provided it is not in the mother-tongue subject (Hebrew for the Jewish sector, Arabic for the Arab and Druze sectors) and not in social involvement.
- **A grade of 01-04 is a chosem grade.** It forces a re-sit and is excluded from both the final subject grade and eligibility. Compensation cannot rescue it.
- **Compensation (kelal ha-shipuy) reaches lower.** A final grade of **05 to 44** in ONE subject only still yields a certificate, provided that grade is not in the mother tongue and the student's grades in two subjects at 3, 4 or 5 units reach a cumulative total:

| Unit combination | Required total of the two grades |
|---|---|
| 5 + 5 | 140 |
| 5 + 4 | 144 |
| 5 + 3 | 146 |
| 4 + 4 | 146 |
| 4 + 3 | 148 |
| 3 + 3 | 150 |

Check this first when a student believes one bad result cost them their certificate.

#### Bonus Points for 5-Unit Subjects

Students who take subjects at 5-unit level receive bonus points on their Bagrut average. Bonuses are flat per subject (not tiered by score) and require a minimum grade of 60 at every institution below. **There is no single national bonus table.** Quote the target university's own table. Verified tables are in `references/university-admission-guide.md`. Headline figures: 5-unit Mathematics is +30 at the Technion and +35 at TAU; 5-unit English is **+25 at both**; the Technion pays +30 for each subject in a qualifying science/technology combination and counts Mathematics units double.

**Do not generalize a table across institutions.** The +12.5 for 4-unit English is a TAU figure; Computer Science is +25 at the Technion but not named in TAU's +25 row; TAU awards nothing for a combination-of-subjects grade.

Universities also compute a **best (optimal) average**, dropping some subjects that pull it down. Each has its own list of what stays (see the admission guide): literature and Bible at the Technion, not at TAU. TAU's example moves from 97.81 to 108.39 by dropping three. The bundled calculator averages every subject, so it can be off either way.

Compute grades:

```bash
python scripts/bagrut-calculator.py --mode subject --exam 82 --magen 90 --exam-weight 70
python scripts/bagrut-calculator.py --mode average --subjects "math:5:88,english:5:92,history:3:78,bible:3:80,hebrew:5:85,literature:3:76"
```

#### Magen Grade Details

The magen (מגן) grade is set by the school from in-class tests, assignments, attendance and participation, and the teacher's overall assessment.

**Special provisions:**
- New immigrants (olim chadashim) receive a points bonus in **every subject they sit on the regular written paper in Hebrew**, mathematics and sciences included. **The level is set by the grade the student entered the Israeli school system in, not by their Hebrew proficiency** (circular Hora'at Keva 0045): level alef = arrived in grades 1-3, level bet = grades 4-8, level gimel = grades 9-12. The bonus is **+10 at level alef and +15 at levels bet and gimel**. Separately, the external **English** written exam carries **+10 at all three levels**, added once to the final weighted grade, except for students who came from countries where English is an official language.
- The Hebrew-paper bonus is added twice: by the school to the annual grade, and automatically by the Exams Division to the exam grade. **An external examinee must show the oleh certificate when opening the file and ask the externs administration for the oleh accommodations by the end of registration.** The bonus applies only to regular Hebrew-language written papers, **not** to an oleh question paper, a bilingual paper, or an oral substitute, so the student picks one track. It also **does not apply to the 30% school-assessment component** or to alternative assessment.
- The benefit lasts 10 years from the date of aliyah or until age 23, whichever is later; Ethiopian immigrants are entitled for 12 years or until age 25, whichever is later.
- Students with learning disabilities may receive testing accommodations, such as extra time or an oral exam (see Step 5)

### Step 3: Psychometric Entrance Test (PET)

The Psychometric Entrance Test (מבחן פסיכומטרי) is administered by NITE (מאל"ו, the National Institute for Testing and Evaluation).

#### Test Structure

Since the December 2026 session the test has **two domains, weighted equally**:

| Domain | Weight in the general score |
|---------|----------------------|
| Quantitative Reasoning (חשיבה כמותית) | 50% |
| Verbal Reasoning (חשיבה מילולית); the writing task is 25% of this domain | 50% |

NITE also reports two emphasis scores, each weighting one domain **three times** the other. The programme decides which score it uses. The scale stays 200-800.

**English is no longer in the test.** It is a separate computerized test, AMIRNET (below). Scores from the older three-domain test (verbal, quantitative and English) remain valid for at least 7 years.

#### What Happens to a Score Already Taken

For students holding a pre-December-2026 score:

- **NITE publishes a recomputed two-domain score for old sittings from October 2026**, in the personal area alongside the original.
- **At TAU**, from the תשפ"ח season as a **two-year pilot**: sat only the old format, you get the **higher** of the three-domain and recomputed two-domain scores; only the new format, the two-domain result; both, the highest of all three. **Exception, applying for semester B of תשפ"ז**: TAU uses the three-domain score; only for someone who sat in December 2026 does it use that sitting's two-domain score.
- **The Technion decided differently.** From registration for spring תשפ"ז it still computes a **three-part** score: verbal 0.4, quantitative 0.4, English 0.2. So anyone who sits from December 2026 must also bring an English score (AMIRNET, AMIR or the English part of an older psychometric). It uses the highest valid two-domain score and the highest valid English score. Its English threshold is 104 (medicine 120).
- **Do not assume other institutions match either.** HUJI takes the highest score that fits the programme, old format or new; BGU does so from תשפ"ח. Others were not checked. Ask the target institution before paying to re-sit.

#### Scoring

- General score **200-800**; each domain also scored **50-150**
- NITE states most departments require a score **close to the average, 550**, with only a few faculties such as medicine and law needing an exceptionally high one
- Scores are normed against all examinees since December 1983, so the session chosen does not affect the score
- Valid for admission **at least 7 years**. The period is set by the institutions, not NITE, so confirm with the target institution

NITE publishes yearly means and standard deviations at `https://www.nite.org.il/research-and-publications/statistical-data/`. The 2025 report (mean 553.8, standard deviation 100.4) covers the **old three-domain test**, so name the year and do not present it as current.

#### Test Dates

| Test date | Languages | Registration and accommodations close | Scores forecast |
|---|---|---|---|
| 18-19.4.2027 | Hebrew, Arabic, combined Hebrew-English, Russian, French | 10.2.2027 | 3.6.2027 |
| 1.7.2027 | the same five | 13.5.2027 | 15.8.2027 |
| 6-7.9.2027 | **Hebrew and Arabic only** | 12.7.2027 | 22.10.2027 |

(December 2026 scores are forecast for 20.1.2027.)

- **The registration-close date is also the accommodations deadline, and NITE runs its own accommodations track.** Documents and appeals must also arrive by that date and a check takes up to 25 working days, so NITE asks for the request **at least two months earlier**: for April 2027 file now, for July by 13.3, for September by 12.5. Ask again for every session and for AMIRNET. A Ministry Bagrut accommodation does NOT carry over.

Sessions can be postponed for security or holiday reasons. Confirm against `https://www.nite.org.il/test-dates-and-prices/`.

#### Registration

1. Register online at the NITE website (`https://www.nite.org.il`)
2. Fees for every session above: **495 NIS** standard, 745 late, 1,240 on the test day, 90 to change the date. Late and same-day registration are not offered at every session, and changing the date is free while registration is still open.
3. NITE publishes one registration-close date per session (table above) and no opening date. Late registration, only if places remain, ends 8 working days before the first test day. It gives no choice of region and is **not open for accommodated tests**.
4. The languages depend on the session; see below.
5. Results: read the per-session score-forecast date from the test-dates table
6. Fees for cancelling or changing, re-checks, and which institutions get the score automatically: `references/nite-tests-and-procedures.md`

#### Available Languages

What is offered varies by session (see the table). In the combined version the test appears in both English and Hebrew, with certain words translated into Italian, Portuguese and Spanish. NITE's language list has no full Spanish version.

#### The Standalone English Test (AMIRNET)

From December 2026 this, not the psychometric, establishes a candidate's university English level, and at the Technion it is also part of the admission score. Full detail (scale, fee, equivalence to AMIR and AMIRAM, retake interval) is in `references/university-admission-guide.md`. Two points must be said out loud to anyone sitting from December 2026:

- **AMIRNET is a separate registration and a separate fee.** The two-domain psychometric gives no English score. Unless the candidate holds an English score the institution still accepts, they need to book AMIRNET as its own test on its own date. NITE requires at least 35 days between AMIRNET sittings.
- **NITE sets no exemption (patur) threshold.** Each institution decides what score exempts a student and at what level, and NITE warns that one institution's decision does not bind another. Never quote a universal patur cutoff.

### Step 4: University Admission Score (Sekhem)

The sekhem (ציון סכם) merges the Bagrut average with the psychometric score for admission decisions.

**First ask whether the programme needs the psychometric.** Some admit on the Bagrut average alone. Check the programme's page before paying for a test. Routes: the admission guide.

#### How Sekhem is Calculated

**There is no national 40/60 split, and you should not state one.** Tel Aviv University says that its formula changes from year to year and publishes a linear transformation rather than a percentage split; the Technion publishes one formula for all tracks except architecture, landscape architecture and medicine (S = 0.5 x best average + 0.075 x psychometric - 19, with the average capped at 119); BGU weighs the two equally in its general sekhem (תשפ"ז catalogue), but uses a quantitative sekhem for some departments, such as computer science and economics, and a separate one for engineering; HUJI's Bagrut page gives no weights. Send the student to the institution's own calculator; any number from this skill is rough orientation. Detail in `references/university-admission-guide.md`.

#### Sekhem Optimization Strategy

On the Bagrut side: take 5-unit subjects that carry a bonus at the target institution, clear grade 60 in each (below it the bonus is zero), and work on the magen in papers that have one. On the psychometric side, put preparation into the weakest domain, where the marginal point is cheapest. NITE sets no limit on re-sits, consecutive dates included. First check whether the institution takes the best score.

#### Choosing a 2027 Sitting

Check three things: the language (Russian, French and the combined version only in April or July), the score forecast against the institution's own deadline, and AMIRNET, booked separately and early enough for a second attempt. At HUJI, April 2027 is the last sitting valid for all fields in semester A.

To estimate the sekhem:

```bash
python scripts/bagrut-calculator.py --mode sekhem --bagrut-avg 95.5 --psychometric 680 --bagrut-weight 50 --psychometric-weight 50  # the weights are your assumption
```

### Step 5: Rights, Retakes, and Accommodations

Full table: `references/university-admission-guide.md`. Key points:

- **Moed bet is a summer mechanism only, and only in English, Mathematics and mother tongue.** Winter has none. In the תשפ"ז summer draft it falls on 5-8 July 2027. Failing a subject with no moed bet means waiting for a further session, which can delay the certificate.
- **Winter is narrow.** It offers compulsory subjects only, at the minimum level, plus English and mathematics. Improving a 5-unit elective waits for summer. On the charedi extern track, winter has only English and mathematics.
- **Improving a grade after school.** A graduate can go back through the former school (נבחן משנה) or open an external file. Check the school route first, and ask what happens to the magen. **Schools order summer 2027 papers from 13.12.2026 to 1.2.2027**, so ask early. The highest score counts per questionnaire; a disqualification in an improvement exam also cancels its earlier grades.
- **Appeals are short.** School students: through the school, up to **21 working days** from publication of the grades. The school must explain a gap of at least 10 points from the teacher's assessment, and from 91 up only an exceptional request is possible. External examinees: 21 days, no reasons needed below 91, and they should ask for the scanned booklet at once, no later than 10 days after publication, then file within 11 days of receiving it. Asking for the booklet does not extend the 21 days. The grade can go up, stay the same or go **down**, and the result is final. **A suspected integrity violation is a separate appeal, in writing, by the last date in the notice. Without an appeal the exam is disqualified.** A school student, or a graduate examined through a school, asks the school for the notice at once and appeals only through the school (Shilovit system). An external examinee files with the externs administration, as the notice says. A suspension of a year or more is possible even without an appeal, and an appeal can end in a more serious finding. Ask the school or the externs administration whether a further appeal exists and by when.
- **Learning-disability accommodations** go through the school. **For a school student, 25% extra time is approved by the school's committee and needs no diagnosis.** Higher levels go to a committee and usually need one. External examinees need a diagnosis or a specialist doctor's document even for extra time. Summer 2027 deadlines depend on the route: special education by 13.4.2027; district committee (learning disability or ADHD, grade 11, and grade 10 sitting 35% papers) **closed 1.12.2026**; ערר מל"ל for grade 10 **closed for opening 20.12.2026**; medical grounds and graduates by 15.3.2027. If a date has passed, ask the school today what was filed. "Who files where" in the admission guide has the details. **A Ministry accommodation does not transfer to NITE**.
- **Combat reservists, winter תשפ"ז.** A Ministry notice of 14.12.2026 gives a holder of a combat certificate with at least 90 consecutive days of reserve duty, ending on or after 10.12.2026: an adapted paper where one exists, otherwise +10% on the exam score (+5% if an adapted paper was already approved), and 25% extra time. **Apply up to one week before the exam and have the approval in hand before it; nothing is retroactive.** Routes are in the reference file. Summer rules are not published yet. If a call-up makes someone miss a psychometric session, ask NITE about a date change.
- **External examinees: registration** runs 1 September to 20 November for winter and 1 February to 20 March for summer. Minimum age is 16 years and 2 months; under 18, opening a file also needs an exemption from the Compulsory Education Law and the last school's removal confirmation. Missed winter? Someone with an open file can still use late registration between 27.12.2026 and 7.2.2027, only on the Sunday the Ministry lists for that subject (not always the exam week: Hebrew for Druze is 17.1.2027), without accommodations.
- **External examinees: accommodations take two steps.** Request them in the same windows. Then *realise* them (מימוש) in the online system, within 14 days of a first approval of types such as a reader, scribe or oral exam, and again **before every session**, by 20 November or 20 March. Approval alone arranges nothing. Accommodations approved at school can carry over; see the reference file.
- **2026-27 (תשפ"ז) exam calendar.** Winter is final (published 14.9.2026): first exam 28.12.2026, and most subjects end by 4.2.2027, with Hebrew for Arab-sector schools on 9.2.2027. Summer is still a **draft** (29.11.2026): exams from 5.5.2027, with moed bet ending 8.7.2027. Check the subject's date in the current timetable.

### Step 6: Key Terms Reference

A bilingual glossary of the terms used on Ministry, NITE and university pages is in `references/bagrut-subjects-and-units.md`.

## Examples

### Example 1: Calculate Bagrut Subject Grade

User says: "I got 78 on my math Bagrut exam and my magen is 85. What's my final grade?"

Actions:
1. Ask which paper, how many units, and when it was sat. Mathematics has more than one paper, so 78 and 85 give the grade of **one paper**. The current papers with a magen are 50/50: (78 x 0.5) + (85 x 0.5) = 39 + 42.5 = 81.5.
2. Run: `python scripts/bagrut-calculator.py --mode subject --exam 78 --magen 85 --exam-weight 50`
3. Get the other paper. At 5 units 35571 counts 60% and 35572 counts 40%. If 81.5 is 35571 and the second paper is 90: (81.5 x 0.6) + (90 x 0.4) = 84.9.
4. If it was sat in summer 2026, also try 40/60: (78 x 0.4) + (85 x 0.6) = 82.2. The better result counts.
5. Only then add a university bonus, on the final certificate grade: at 5 units +30 at the Technion, +35 at TAU.

Result: 81.5 for this paper, a clear statement that it is not yet the final mathematics grade, and the list of what is missing. In a 70/30 paper, such as physics, the same two grades give 54.6 + 25.5 = 80.1.

### Example 2: Plan Psychometric Preparation

User says: "I'm taking the psychometric in July 2027. My practice scores are Quantitative 130, Verbal 105, English 120. How should I prepare?"

Actions:
1. English is no longer in this test. The student needs AMIRNET, booked separately, for the English level and, at the Technion, for the admission score itself.
2. On the 50-150 domain scale Verbal at 105 is the weak spot. Average of the two domains: (130 + 105) / 2 = 117.5. With quantitative emphasis: (3 x 130 + 105) / 4 = 123.75. With verbal emphasis: (130 + 3 x 105) / 4 = 111.25. So check which score the target programme uses. NITE's autumn 2026 practice test has a table for estimating the 200-800 score: 581-607, 608-634 and 555-580 respectively. It is an estimate only.
3. Direct study to Verbal Reasoning, including the writing task.
4. Give the dates: test 1.7.2027, registration and accommodations close 13.5.2027, scores forecast for 15.8.2027.

### Example 3: Estimate University Admission Score

User says: "My Bagrut average is 98 and my psychometric is 720. Can I get into computer science at the Technion?"

Actions:
1. Ask whether 98 already includes the Technion's bonuses and double-counted mathematics units. If it is a plain certificate average, the Technion's best average will be different.
2. If 98 is the Technion best average, its published formula gives 0.5 x 98 + 0.075 x 720 - 19 = 49 + 54 - 19 = 84. Say it is an estimate: the Technion's own calculation is the binding one.
3. Do not quote a threshold from memory. The Technion publishes estimated thresholds for each track and semester and changes them: open `https://admissions.technion.ac.il/sechem-for-admission/sekem/` and the summary table linked there, and compare.
4. Ask which psychometric the 720 is. The Technion uses a three-part score that includes English, so a December 2026 or later sitting also needs an English score.

## Bundled Resources

### Scripts
- `scripts/bagrut-calculator.py` - subject grades, weighted averages with per-institution bonuses (`--institution technion|tau`; `--certificate arabic|hebrew` if it asks), and an admission-score estimate that requires weights.

### References
- `references/bagrut-paper-weights.md` - exam and magen weights by paper, mathematics combinations, and wartime reliefs by session.
- `references/bagrut-subjects-and-units.md` - subjects, unit levels, mandatory vs elective status, bonus rules, and the bilingual glossary.
- `references/university-admission-guide.md` - verified bonus tables, PET session and fee tables, AMIRNET, the full rights table, and the Dec-2026 transition.
- `references/nite-tests-and-procedures.md` - re-sits, accommodations, fees, re-checks, other NITE tests.

## Gotchas

- The PET scale is 200-800, not the SAT's 200-1600.
- Bonus points are flat per subject (not tiered by score), but vary by institution and there is no national table. 5-unit English is +25 at BOTH the Technion and TAU; 4-unit English at +12.5 is a TAU number and wrong elsewhere.
- Universities compute a **best (optimal) average** that drops weak subjects, each by its own rules. Averaging every subject can understate the applicant.
- Each institution calculates the sekhem on its own formula, revised annually and sometimes per programme.
- 70/30 is not universal: most mathematics papers are 50/50, some papers in other subjects have other weights too, and a relief may change the split for one session. It is the grade of one questionnaire, not the final grade in a subject with several, or where 30% is alternative assessment.
- The Bagrut passing grade is 55; the minimum grade earning a university bonus is a separate threshold of 60.
- External examinees have NO magen: only their exam scores count, on the papers' weights.


## Reference Links

| Source | URL | What to Check |
|--------|-----|---------------|
| Ministry of Education - certificate composition | https://exams.education.gov.il/certificates/composition-of-certificate/ | The 70/30 split, per questionnaire |
| Ministry of Education - questionnaire booklet | https://exams.education.gov.il/certificates/questionnaires-file/ | Weights of every paper, by number |
| Summer 2026 exam instructions (PDF) | https://meyda.education.gov.il/files/Exams/FinalInsrtuctionsMoedSumExams16042026.pdf | 60/40, the mathematics change, circles |
| Ministry of Education - certificate eligibility | https://exams.education.gov.il/certificates/eligibility-for-matriculation-certificate/ | 21-unit minimum, the 5-unit requirement, failing grades, per-sector core units |
| Circular Hora'at Keva 0230 | https://apps.education.gov.il/Mankal/horaa.aspx?siduri=285 | The 70/30 weighting, subjects with several papers, what winter offers |
| Circular Hora'at Keva 0045 | https://apps.education.gov.il/Mankal/horaa.aspx?siduri=83 | New-immigrant levels, the point bonuses, and the duration rules |
| NITE (Psychometric Entrance Test) | https://www.nite.org.il | Test dates, registration, preparation materials |
| NITE - dates and prices | https://www.nite.org.il/test-dates-and-prices/ | Sessions, close dates, fees |
| NITE - two-domain score calculation | https://www.nite.org.il/two-domain-psychometric-entrance-test/scores/calculation/ | The equal verbal/quantitative weighting and the two emphasis scores |
| Technion - bonus coefficients | https://admissions.technion.ac.il/calculation-of-the-median-grade/ | The Technion's own 5-unit bonus table and the double-weighting of Mathematics |
| Technion - sekhem formula | https://admissions.technion.ac.il/summary-score-calculation-table/ | The formula and the 119 cap |
| Technion - admission by sekhem | https://admissions.technion.ac.il/sechem-for-admission/sekem/ | Estimated thresholds and entry requirements |
| Tel Aviv University - computing the average | https://go.tau.ac.il/he/ba/how-to-calculate | TAU's bonus table, the best-average method, and the adaptation-score formula |
| Tel Aviv University - Dec 2026 psychometric change | https://go.tau.ac.il/he/psychometric-test | How TAU treats an existing three-domain score under the reform |
| Kol Zchut - bagrut rights | https://www.kolzchut.org.il/he/בחינות_בגרות | Retake rights, appeals, accommodations, foreign-diploma recognition |
| Externs regulations (PDF) | https://meyda.education.gov.il/files/Exams/TakanonExterni092026.pdf | Extern registration windows, accommodations, appeals, questionnaire weights |
| Ministry of Education - תשפ"ז exams circular (PDF) | https://meyda.education.gov.il/files/Exams/HozerYearTashpaz2027.pdf | Humanities schemes, ended reliefs, appeals, deadlines |

## Troubleshooting

### Error: "My calculated Bagrut average doesn't match my school's number"

Cause: schools and universities include different subjects and apply bonuses differently; universities also build a best average rather than a straight one.

Solution: check which subjects are in scope, check whether bonuses were applied, treat the official Ministry certificate as authoritative for the grades themselves, and expect each university to recalculate on its own formula.

### Error: "The sekhem I calculated doesn't match the university's calculator"

Cause: institutions use their own formulas, with subject bonuses, rounding rules and normalization that a simple weighted average cannot reproduce. TAU, for instance, applies a two-stage linear transformation that is revised annually.

Solution: use the institution's own calculator; treat this skill's number as orientation only; contact the admissions office for an exact figure.

### Error: "I sat the old psychometric. Is my score worthless now?"

Existing scores keep their full validity period. See "What Happens to a Score Already Taken" in Step 3 for the recomputed score and the rules of TAU, the Technion, HUJI and BGU, and confirm with the target institution before paying to re-sit.

### Error: "I don't know my magen grade yet"

Solution: estimate from recent in-class test averages, run several scenarios to see the range, and keep improving classwork, since the magen is 30% of most papers that have one and 50% in most mathematics papers.
