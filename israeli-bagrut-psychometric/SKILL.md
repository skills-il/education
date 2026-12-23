---
name: israeli-bagrut-psychometric
description: Guide users through Israel's Bagrut matriculation exams and Psychometric entrance test (PET) system. Use when user asks about bagrut study units, psychometric scores, exam structure, university entrance requirements, sekher calculation, or study planning. Covers the Bagrut grading formula (70% exam + 30% magen per exam paper), PET scoring (200-800), NITE registration, test dates, and strategies for maximizing combined admission scores (sekhem). Prevents confusion between the many overlapping terms and formulas in the Israeli higher-education admissions process. Do NOT use for university-specific admission thresholds, post-secondary academic advising, or non-Israeli education systems.
license: MIT
allowed-tools: Bash(python:*) Read
compatibility: Requires Claude Code or compatible AI coding agent
---


# Israeli Bagrut & Psychometric Guide

## Legal notice

This is a free informational tool operating through an AI model. It explains the Bagrut and psychometric rules and computes averages and grades from the figures you enter. Its output is an orientation estimate only. It is not an official grade, not an admission decision, and it does not determine entitlement to a Bagrut certificate, to accommodations, or to any benefit. The binding calculation belongs to the Ministry of Education, to NITE, and to the institution, and each institution computes a sekhem on its own formula, revised annually. An AI model can err or present an incorrect figure, so verify every date, amount and condition against the official source. This tool is not a substitute for advice that takes account of an individual's own circumstances and needs.


## Instructions

### Step 1: Identify the User's Goal

Work out which of four things the user needs: Bagrut planning (study units, subject requirements, magen), psychometric preparation (structure, scoring, registration, dates), university admissions (sekhem and requirements), or grade calculations (averages, subject grades, bonuses).

Ask before answering if it is unclear. A student choosing Bagrut subjects has very different needs from one estimating a sekhem for applications.

### Step 2: Bagrut (Matriculation) Exam System

The Bagrut (בגרות) is Israel's national matriculation exam system administered by the Ministry of Education. Students take exams during grades 10-12.

#### Where the Baseline Bends

Treat the formula and unit numbers here as the standard baseline and send the student to the Ministry's current-year subject document for deviations. Last year's wartime reliefs applied to תשפ"ו only and do not continue in 2026-27 (תשפ"ז).

#### Bagrut Grade Formula

For a school student, this gives the grade of **one exam paper (questionnaire)**, not always of the whole subject:

| Component | Weight | Description |
|-----------|--------|-------------|
| External exam (בחינה חיצונית) | 70% | The national Bagrut exam |
| Magen grade (ציון מגן) | 30% | Teacher's assessment based on classwork, attendance, behavior |

**Questionnaire grade** = (Exam Score x 0.7) + (Magen Score x 0.3)

Before calling it final, ask the school two things:

- **How many papers does the subject have?** Mathematics, English and physics have more than one, as do Bible and oral law in state-religious schools and Hebrew in Arab and Druze schools (circular 0230). Compute each, then combine them on the school's weights.
- **Is part of it graded only by the school?** That part is usually 30%, and the examined part is 70%. With one paper that makes **49% exam, 21% magen, 30% school-only**. In English one module is graded by the school alone. The flexible humanities scheme has **no magen**: 35% exam, 35% two online tasks, 30% school-only (50/20/30 in 1-unit subjects).

**This formula does not apply to external examinees.** An extern has no school and therefore no magen. Their subject grade is built from the weights of the questionnaires they sit (one 100% paper, or 60/40, 70/30 and similar), so "protect your magen" is meaningless advice. On a re-sit of the same questionnaire the highest score counts. On a change of level (say from 3 to 4 units), the grade at the last level decides.

Do not assert a wartime "60% exam / 40% magen" option: no circular supports it. If a student was told about such a split, ask for the circular reference rather than confirming it.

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

Check this first when a student believes one bad result cost them their certificate. It usually has not.

#### Bonus Points for 5-Unit Subjects

Students who take subjects at 5-unit level receive bonus points on their Bagrut average. Bonuses are flat per subject (not tiered by score) and require a minimum grade of 60 at every institution below. **There is no single national bonus table.** Quote the target university's own table, never a generic one:

Full verified tables are in `references/university-admission-guide.md`. Headline figures: 5-unit Mathematics is +30 at the Technion and +35 at TAU; 5-unit English is **+25 at both**; the Technion pays +30 for each subject in a qualifying science/technology combination and counts Mathematics units double.

**Do not generalize a table across institutions.** The +12.5 for 4-unit English is a TAU figure; Computer Science is +25 at the Technion but not named in TAU's +25 row; TAU awards nothing for a combination-of-subjects grade.

Universities also compute a **best (optimal) average**, dropping the subjects that pull it down. TAU's worked example moves from 97.81 to 108.39 by dropping three. The bundled calculator averages every subject, so its output can be too low or too high.

Use `scripts/bagrut-calculator.py` to compute grades:

```bash
python scripts/bagrut-calculator.py --mode subject --exam 82 --magen 90
python scripts/bagrut-calculator.py --mode average --subjects "math:5:88,english:5:92,history:3:78,bible:3:80,hebrew:5:85,literature:3:76"
```

#### Magen Grade Details

The magen (מגן) grade is set by the school from in-class tests, assignments, attendance and participation, and the teacher's overall assessment.

**Special provisions:**
- New immigrants (olim chadashim) receive a points bonus in **every subject they sit on the regular written paper in Hebrew**, mathematics and sciences included. **The level is set by the grade the student entered the Israeli school system in, not by their Hebrew proficiency** (circular Hora'at Keva 0045): level alef = arrived in grades 1-3, level bet = grades 4-8, level gimel = grades 9-12. The bonus is **+10 at level alef and +15 at levels bet and gimel**. Note that it runs counter to intuition, with the earliest arrivals receiving less. Separately, the external **English** written exam carries **+10 at all three levels**, added once to the final weighted grade, except for students who came from countries where English is an official language.
- The Hebrew-paper bonus is added twice: by the school to the annual grade, and automatically by the Exams Division to the exam grade. **An external examinee must show the oleh certificate when opening the file and ask the externs administration for the oleh accommodations by the end of registration.** The bonus applies only to regular Hebrew-language written papers, **not** to an oleh question paper, a bilingual paper, or an oral substitute, so the student picks one track. It also **does not apply to the 30% school-assessment component** or to alternative assessment.
- The benefit lasts 10 years from the date of aliyah or until age 23, whichever is later; Ethiopian immigrants are entitled for 12 years or until age 25, whichever is later. (Do not confuse the 10-year window with the separate 4-year continuous-absence rule that defines returning-resident status.)
- Students with learning disabilities may receive testing accommodations (extra time, oral exams) following a recognized diagnosis (see Step 5)

### Step 3: Psychometric Entrance Test (PET)

The Psychometric Entrance Test (מבחן פסיכומטרי, or "Psychometri") is administered by NITE (the National Institute for Testing and Evaluation, מרכז ארצי לבחינות ולהערכה, known in Hebrew as מאל"ו).

#### Test Structure

Since the December 2026 session the test has **two domains, weighted equally**:

| Domain | Weight in the general score |
|---------|----------------------|
| Quantitative Reasoning (חשיבה כמותית) | 50% |
| Verbal Reasoning (חשיבה מילולית); the writing task is 25% of this domain | 50% |

NITE also reports two emphasis scores, each weighting one domain **three times** the other. The programme decides which of the three scores it uses. The scale stays 200-800.

**English is no longer in the test.** It is a separate computerized test, AMIRNET (below). Scores from the older three-domain test (verbal, quantitative and English) remain valid for at least 7 years.

#### What Happens to a Score Already Taken

For students holding a pre-December-2026 score:

- **NITE publishes a recomputed two-domain score for old sittings from October 2026**, in the personal area alongside the original.
- **At TAU**, from the תשפ"ח season as a **two-year pilot**: sat only the old format, you get the **higher** of the three-domain and recomputed two-domain scores; only the new format, the two-domain result; both, the highest of all three. **Exception, applying for semester B of תשפ"ז**: TAU uses the three-domain score; only for someone who sat in December 2026 does it use that sitting's two-domain score.
- **The Technion decided differently.** From registration for spring תשפ"ז it still computes a **three-part** score: verbal 0.4, quantitative 0.4, English 0.2. So anyone who sits from December 2026 must also bring an English score (AMIRNET, AMIR or the English part of an older psychometric). It uses the highest valid two-domain score and the highest valid English score. Its English threshold is 104 (medicine 120).
- **Do not assume other institutions match either.** Each decides independently; no such rule was found for HUJI or BGU, and the others were not checked. Ask the target institution before paying to re-sit.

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
3. NITE publishes a single registration-close date per session (see the table above), not an open date and a separate late-registration deadline. Do not state deadlines it has not published.
4. The languages depend on the session; see below.
5. Results: read the per-session score-forecast date from the test-dates table
6. No early-registration discount appears on NITE's fee tables, which list only registration and date-change items. Score reporting to institutions is done from the personal area

#### Available Languages

What is offered varies by session (see the table). In the combined version the test appears in both English and Hebrew, with certain words translated into Italian, Portuguese and Spanish. There is no full Spanish version.

#### The Standalone English Test (AMIRNET)

From December 2026 this, not the psychometric, establishes a candidate's university English level, and at the Technion it is also part of the admission score. Full detail (scale, fee, equivalence to AMIR and AMIRAM, retake interval) is in `references/university-admission-guide.md`. Two points must be said out loud to anyone sitting from December 2026:

- **AMIRNET is a separate registration and a separate fee.** Sitting the two-domain psychometric leaves the candidate with NO English score and no university English placement until they book AMIRNET as its own test on its own date. NITE requires at least 35 days between AMIRNET sittings.
- **NITE publishes no exemption (patur) threshold table.** Each institution decides what score exempts a student and at what level, and NITE warns that one institution's decision does not bind another. Never quote a universal patur cutoff.

### Step 4: University Admission Score (Sekhem)

The sekhem (ציון סכם) is the combined score used by Israeli universities for admissions decisions. It merges the Bagrut average with the Psychometric score.

#### How Sekhem is Calculated

**There is no national 40/60 split, and you should not state one.** Tel Aviv University says outright that its weighting formula changes from year to year and publishes a linear transformation rather than a percentage split; the Technion publishes one formula for all tracks except architecture, landscape architecture and medicine (S = 0.5 x best average + 0.075 x psychometric - 19, with the average capped at 119); no weighting numbers were found on the Hebrew University's Bagrut page. So the formula depends on the institution and is revised. Send the student to the institution's own calculator; any number from this skill is rough orientation. Detail in `references/university-admission-guide.md`.

#### Sekhem Optimization Strategy

On the Bagrut side: take 5-unit subjects that carry a bonus at the target institution, clear grade 60 in each (below it the bonus is zero, so a 59 and a 61 are far further apart than two points), and work on the magen in papers that have one. On the psychometric side, put preparation into the weakest domain, where the marginal point is cheapest. Before advising a re-sit, check NITE's rules on repeat sittings and whether the institution takes the best of several scores; neither is a national rule.

#### Choosing a 2027 Sitting

Check three things: the language (Russian, French and the combined version only in April or July), the score forecast against the institution's own deadline, and AMIRNET, booked separately and early enough for a second attempt.

Use `scripts/bagrut-calculator.py` to estimate the sekhem:

```bash
python scripts/bagrut-calculator.py --mode sekhem --bagrut-avg 95.5 --psychometric 680 --bagrut-weight 40 --psychometric-weight 60
```

### Step 5: Rights, Retakes, and Accommodations

Statutory rights administered by the Ministry, commonly needed and easy to miss. The full table is in `references/university-admission-guide.md`. The points that most often decide an outcome:

- **Moed bet is a summer mechanism only, and only in English, Mathematics and mother tongue.** Winter has none. In the תשפ"ז summer draft it falls on 5-8 July 2027. Failing a subject with no moed bet means waiting for a further session, which can delay the certificate and army-deferral planning.
- **Winter is narrow.** It offers compulsory subjects only, at the minimum level, plus English and mathematics. Improving a 5-unit elective waits for summer. On the charedi extern track, winter has only English and mathematics.
- **Improving a grade after school.** A graduate can go back through the former school (נבחן משנה) or open an external file. Check the school route first, and ask what happens to the magen. **Schools order summer 2027 papers from 13.12.2026 to 1.2.2027**, so ask early. The highest score counts per questionnaire; a disqualification in an improvement exam also cancels its earlier grades.
- **Appeals are short.** School students: through the school, up to **21 working days** from publication of the grades. External examinees: 21 days, and they should ask for the scanned booklet at once, no later than 10 days after publication, then file within 11 days of receiving it. Asking for the booklet does not extend the 21 days. The grade can go up, stay the same or go **down**, and the result is final.
- **Learning-disability accommodations** need a recognised diagnosis and go through the school. The route decides the summer 2027 deadline: (1) special education: the school's pedagogic committee, reported by 13.4.2027; (2) grade 10 whose middle school ran מלקויות ללמידה: ערר מל"ל, opening **closed 20.12.2026**, so ask today; all requests by 20.1.2027; (3) other learning-disability or ADHD cases (grade 11, and grade 10 sitting 35% papers): the district committee, **closed 1.12.2026**, so ask today what was filed (appeal within 14 days of the answer); (4) medical or mental-health grounds and graduates' diagnoses: by 15.3.2027. See the reference file. **A Ministry accommodation does not transfer to NITE**, which runs its own separate application (see Step 3).
- **Combat reservists, winter תשפ"ז.** A Ministry notice of 14.12.2026 gives a holder of a combat certificate with at least 90 consecutive days of reserve duty, ending on or after 10.12.2026: an adapted paper where one exists, otherwise +10% on the exam score (+5% if an adapted paper was already approved), and 25% extra time. **Apply up to one week before the exam and have the approval in hand before it; nothing is retroactive.** Routes are in the reference file. Summer rules are not published yet. If a call-up makes someone miss a psychometric session, ask NITE about a date change.
- **External examinees: registration** runs 1 September to 20 November for winter and 1 February to 20 March for summer. Minimum age is 16 years and 2 months. Missed winter? Someone with an open file can still use late registration between 27.12.2026 and 7.2.2027, only on the Sunday the Ministry lists for that subject (not always the exam week: Hebrew for Druze is 17.1.2027), without accommodations.
- **External examinees: accommodations take two steps.** Request them in the same windows. Then *realise* them (מימוש) in the online system, within 14 days of a first approval of types such as a reader, scribe or oral exam, and again **before every session**, by 20 November or 20 March. Approval alone arranges nothing. Accommodations approved at school can carry over; see the reference file.
- **2026-27 (תשפ"ז) exam calendar.** Winter is final (published 14.9.2026): first exam 28.12.2026, and most subjects end by 4.2.2027, with Hebrew for Arab-sector schools on 9.2.2027. Summer is still a **draft** (29.11.2026): exams from 5.5.2027, with moed bet ending 8.7.2027. Read the subject's date off the Ministry's current timetable.

Always check the Ministry's student portal and Kol Zchut for current-year deadlines and forms.

### Step 6: Key Terms Reference

A bilingual glossary of the terms used on Ministry, NITE and university pages is in `references/bagrut-subjects-and-units.md`. Search official sites with the Hebrew term; the English one usually returns nothing.

## Examples

### Example 1: Calculate Bagrut Subject Grade

User says: "I got 78 on my math Bagrut exam and my magen is 85. What's my final grade?"

Actions:
1. Ask which paper this is, and how many units. Mathematics has more than one paper, so 78 and 85 give the grade of **one paper**: (78 x 0.7) + (85 x 0.3) = 54.6 + 25.5 = 80.1.
2. Run: `python scripts/bagrut-calculator.py --mode subject --exam 78 --magen 85`
3. Get the other paper's exam and magen, and the weights, from the school. For example, a second paper at 90 with weights 60/40 gives (80.1 x 0.6) + (90 x 0.4) = 84.1.
4. Only then add a university bonus, on the final certificate grade: at 5 units +30 at the Technion, +35 at TAU.

Result: 80.1 for this paper, a clear statement that it is not yet the final mathematics grade, and the list of what is missing.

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
1. Ask whether 98 already includes the Technion's bonuses and double-counted mathematics units. If it is a plain certificate average, the Technion's best average will be different, usually higher.
2. If 98 is the Technion best average, its published formula gives 0.5 x 98 + 0.075 x 720 - 19 = 49 + 54 - 19 = 84. Say it is an estimate: the Technion's own calculation is the binding one.
3. Do not quote a threshold from memory. The Technion publishes estimated thresholds for each track and semester and changes them: open `https://admissions.technion.ac.il/sechem-for-admission/sekem/` and the summary table linked there, and compare.
4. Ask which psychometric the 720 is. The Technion uses a three-part score that includes English, so a December 2026 or later sitting also needs an English score.

Result: an estimate on the Technion's own formula, and the live page to compare it with.

## Bundled Resources

### Scripts
- `scripts/bagrut-calculator.py` - subject grades, weighted averages with per-institution bonuses (`--institution technion|tau`), and an admission-score estimate that requires explicit weights. `--help` for usage.

### References
- `references/bagrut-subjects-and-units.md` - subjects, unit levels, mandatory vs elective status, bonus rules, and the bilingual glossary.
- `references/university-admission-guide.md` - verified bonus tables, PET session and fee tables, AMIRNET, the full rights table, and the Dec-2026 transition.

## Gotchas

- The Israeli academic year runs October-July, so agents misplace exam scheduling and application deadlines.
- The PET scale is 200-800, not the SAT's 200-1600. Confusing them produces wildly wrong comparisons and admission estimates.
- Bonus points are flat per subject (not tiered by score), but vary by institution and there is no national table. Agents emit one universal figure. Concretely: 5-unit English is +25 at BOTH the Technion and TAU, not the "+20 for humanities" commonly assumed; 4-unit English at +12.5 is a TAU number and wrong elsewhere.
- Universities compute a **best (optimal) average** that drops weak subjects. Averaging every subject usually understates the applicant, sometimes by ten points or more.
- Each institution calculates the sekhem on its own formula, revised annually and sometimes per programme. An agent assuming a universal formula produces a confident wrong number. Route to the institution's calculator.
- Plain 70/30 is the grade of one questionnaire. Agents present it as the final grade in mathematics or English, which have several, or in a subject where 30% is alternative assessment.
- English left the psychometric in December 2026 and is tested separately (AMIRNET), and the quantitative and verbal domains are weighted **equally**. Agents trained on the older three-section (40/40/20) structure describe the wrong test.
- The Bagrut passing grade is 55; the minimum grade earning a university bonus is a separate threshold of 60. Agents conflate them.
- The new-immigrant Bagrut benefit lasts 10 years from aliyah (or until age 23, whichever is later; 12 years or until age 25 for Ethiopian immigrants). The 4-year figure belongs to returning-resident status, a different entitlement.
- The oleh bonus level is set by the **grade the student entered Israeli school in** (1-3, 4-8, 9-12), not by current Hebrew proficiency. Agents read "level alef/bet/gimel" as a language level and pick the wrong row.
- Moed bet exists only in summer and only for English, Mathematics and mother tongue. An agent offering a winter moed bet in Biology is inventing a sitting.
- External examinees have NO magen, so their exam carries 100% of the subject grade. An agent applying 70/30 to an extern, or telling them to protect their magen, is describing a mechanism they do not have.


## Reference Links

| Source | URL | What to Check |
|--------|-----|---------------|
| Ministry of Education - certificate composition | https://exams.education.gov.il/certificates/composition-of-certificate/ | The 70/30 split, per questionnaire |
| Ministry of Education - certificate eligibility | https://exams.education.gov.il/certificates/eligibility-for-matriculation-certificate/ | 21-unit minimum, the 5-unit requirement, failing grades, per-sector core units |
| Circular Hora'at Keva 0230 | https://apps.education.gov.il/Mankal/horaa.aspx?siduri=285 | The 70/30 weighting, subjects with several papers, what winter offers |
| Circular Hora'at Keva 0045 | https://apps.education.gov.il/Mankal/horaa.aspx?siduri=83 | New-immigrant levels, the point bonuses, and the duration rules |
| NITE (Psychometric Entrance Test) | https://www.nite.org.il | Test dates, registration, preparation materials |
| NITE - two-domain psychometric (Dec 2026) | https://www.nite.org.il/two-domain-psychometric-entrance-test/ | The two-domain test |
| NITE - dates and prices | https://www.nite.org.il/test-dates-and-prices/ | Sessions, close dates, fees |
| NITE - accommodation requests | https://www.nite.org.il/special-test-accommodations/request-submission/ | Deadline, checking time, new request per session |
| NITE - two-domain score calculation | https://www.nite.org.il/two-domain-psychometric-entrance-test/scores/calculation/ | The equal verbal/quantitative weighting and the two emphasis scores |
| NITE - AMIRNET | https://www.nite.org.il/other-tests/amirnet/ | The standalone English test: 50-150 scale, fee, equivalence to AMIR/AMIRAM |
| Technion - bonus coefficients | https://admissions.technion.ac.il/calculation-of-the-median-grade/ | The Technion's own 5-unit bonus table and the double-weighting of Mathematics |
| Technion - sekhem formula | https://admissions.technion.ac.il/summary-score-calculation-table/ | The formula and the 119 cap |
| Technion - admission by sekhem | https://admissions.technion.ac.il/sechem-for-admission/sekem/ | Estimated thresholds and entry requirements |
| Technion - psychometric change | https://admissions.technion.ac.il/2026/10/11/עדכון-על-שינוי-הבחינה-הפסיכומטרית/ | Why an English score is needed |
| Tel Aviv University - computing the average | https://go.tau.ac.il/he/ba/how-to-calculate | TAU's bonus table, the best-average method, and the adaptation-score formula |
| Tel Aviv University - Dec 2026 psychometric change | https://go.tau.ac.il/he/psychometric-test | How TAU treats an existing three-domain score under the reform |
| Kol Zchut - bagrut rights | https://www.kolzchut.org.il/he/בחינות_בגרות | Retake rights, appeals, accommodations, foreign-diploma recognition |
| Externs regulations (PDF) | https://meyda.education.gov.il/files/Exams/TakanonExterni092026.pdf | Extern registration windows, accommodations, appeals, questionnaire weights |
| Extern late registration, winter | https://exams.education.gov.il/externs/late-moed-winter/ | The Sundays, by subject |
| Reservist reliefs, winter תשפ"ז (PDF) | https://meyda.education.gov.il/files/Exams/HakalotExamsForReserveSoldierWin2027.pdf | Conditions, benefits, routes |
| Ministry of Education - תשפ"ז exams circular (PDF) | https://meyda.education.gov.il/files/Exams/HozerYearTashpaz2027.pdf | Humanities schemes, ended reliefs, appeals, deadlines |

## Troubleshooting

### Error: "My calculated Bagrut average doesn't match my school's number"

Cause: schools and universities include different subjects and apply bonuses differently; universities also build a best average rather than a straight one.

Solution: check which subjects are in scope, check whether bonuses were applied, treat the official Ministry certificate as authoritative for the grades themselves, and expect each university to recalculate on its own formula.

### Error: "The sekhem I calculated doesn't match the university's calculator"

Cause: institutions use their own formulas, with subject bonuses, rounding rules and normalization that a simple weighted average cannot reproduce. TAU, for instance, applies a two-stage linear transformation that is revised annually.

Solution: use the institution's own calculator; treat this skill's number as orientation only; contact the admissions office for an exact figure.

### Error: "I sat the old psychometric. Is my score worthless now?"

Cause: English left the test in December 2026, so a three-domain score no longer matches the new structure.

Solution: existing scores keep their full validity period. See "What Happens to a Score Already Taken" in Step 3 for the recomputed score and the TAU and Technion rules, and have the student confirm with the target institution before paying to re-sit.

### Error: "I don't know my magen grade yet"

Cause: magen grades are finalized close to the exam date and are often unavailable during planning.

Solution: estimate from recent in-class test averages, run several scenarios to see the range, and keep improving classwork, since the magen is 30% of a paper that has one.
