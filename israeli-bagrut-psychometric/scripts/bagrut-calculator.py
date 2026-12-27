#!/usr/bin/env python3
"""
Bagrut & Psychometric Calculator

Calculate the grade of one Bagrut questionnaire, weighted averages with bonus points,
and estimated university admission scores (sekhem).

Usage:
    python bagrut-calculator.py --mode subject --exam 82 --magen 90 --exam-weight 70
    python bagrut-calculator.py --mode subject --exam 78 --magen 85 --exam-weight 50
    python bagrut-calculator.py --mode average --subjects "math:5:88,english:5:92,history:3:78"
    python bagrut-calculator.py --mode sekhem --bagrut-avg 95.5 --psychometric 680 --bagrut-weight W --psychometric-weight W
    python bagrut-calculator.py --mode bonus --grade 88 --units 5
"""

import argparse
import math
import re
import sys
from decimal import ROUND_HALF_UP, Decimal


GRADE_MIN, GRADE_MAX = 0, 100
PET_MIN, PET_MAX = 200, 800
VALID_UNITS = (1, 2, 3, 4, 5)
BONUS_MAX = 50  # above every published bonus; catches typing errors


def _check_range(value: float, low: float, high: float, label: str) -> float:
    """Reject out-of-range, nan and infinite input instead of computing nonsense."""
    if not math.isfinite(value) or value < low or value > high:
        print(f"Error: {label} must be between {low} and {high} (got {value}).")
        sys.exit(1)
    return value


def _check_finite(value: float, label: str) -> None:
    if not math.isfinite(value):
        print(f"Error: {label} must be a number (got {value}).")
        sys.exit(1)


def _number(text: str, label: str) -> float:
    """A typed number, or a clear message instead of a traceback."""
    try:
        value = float(text)
    except ValueError:
        print(f"Error: {label} must be a number (got '{text.strip()}').")
        sys.exit(1)
    _check_finite(value, label)
    return value


def _round_half_up(value: float, digits: int) -> float:
    """96.125 becomes 96.13. Python's round() would give 96.12."""
    step = Decimal(1).scaleb(-digits)
    return float(Decimal(str(round(value, 9))).quantize(step, rounding=ROUND_HALF_UP))


def _check_bonus(value: float, label: str) -> float:
    return _check_range(value, 0, BONUS_MAX, label)


def calculate_subject_grade(exam_score: float, magen_score: float,
                            exam_weight: float = 70) -> float:
    """Grade of ONE questionnaire: exam and magen on that questionnaire's own weights.

    Most papers are 70% exam and 30% magen. The current mathematics papers with an annual
    grade (35371, 35372, 35471, 35472, 35571, 35572) are 50/50 and computer science 899271
    is 60/40 (Ministry questionnaire booklet, updated 6.12.2026). This is the whole subject only when the subject has a single questionnaire and
    no part graded by the school alone. Not for external examinees (no magen) and
    not for the flexible humanities scheme.
    """
    _check_range(exam_score, GRADE_MIN, GRADE_MAX, "exam score")
    _check_range(magen_score, GRADE_MIN, GRADE_MAX, "magen score")
    _check_range(exam_weight, 0, 100, "exam weight")
    return _round_half_up((exam_score * exam_weight + magen_score * (100 - exam_weight)) / 100, 1)


# University bonuses are a flat amount per subject, NOT tiered by score, awarded only
# when the subject grade is at least 60. There is NO national bonus table, so the
# caller must say which institution applies (--institution technion|tau) or pass an
# explicit --bonus. Values and subject lists are transcribed from each institution's own
# page, and every row was tested in its own calculator on 2026-12-24 with made-up grades.
#
# Technion (admissions.technion.ac.il/calculation-of-the-median-grade/):
#   5 units: maths 30; physics/chemistry/biology/six recognised technological 25;
#   literature/Bible/history/English/Arabic/Hebrew-for-Arabic-speakers 25; other listed 20.
#   4 units: 10 for every listed subject. The page states this for "other" listed
#   subjects; for the main ones (maths, English, sciences, literature, Bible, history,
#   Arabic, Hebrew for Arabic speakers, computer science, electronics and computers,
#   biotechnology, biotechnology systems) it was seen only in the calculator
#   (24.12.2026), not as a published rule.
#   Science/technology combination: 30, see technion_combination().
# TAU (go.tau.ac.il/he/ba/how-to-calculate), one table for exams and final papers:
#   5 units: maths 35; English/physics/chemistry/biology/literature/history/Bible 25;
#   other listed 20.  4 units: English and maths 12.5; other listed 10.
#   Arabic depends on the certificate, see TAU_ARABIC.
# At both, a subject that is not on the list earns nothing. A name this script does not
# know therefore stops the run: it is never given a default bonus.
MIN_GRADE_FOR_BONUS = 60
SCIENCES = {"physics", "chemistry", "biology"}
TECHNOLOGICAL = {"computer science", "machine control", "electronics and computers",
                 "engineering sciences", "biotechnology", "biotechnology systems"}
HUMANITIES_25 = {"literature", "history", "bible", "english"}

TECHNION_5U = {"math": 30, "arabic": 25, "hebrew for arabic speakers": 25,
               **{s: 25 for s in SCIENCES | TECHNOLOGICAL | HUMANITIES_25}}
# Recognised technological subjects that also appear in the Technion's tables of other
# subjects, where the page itself states 10 at 4 units.
TECHNION_ALSO_LISTED = {"machine control", "engineering sciences"}
TAU_5U = {"math": 35, **{s: 25 for s in SCIENCES | HUMANITIES_25}}
TAU_4U = {"english": 12.5, "math": 12.5}
# TAU, Arabic only: the bonus depends on the language of the Bagrut certificate.
# 5 units: from the page above. 4 units: from TAU's own calculator
# (ims.tau.ac.il/Md/calc/Bagrut.aspx), because the page names Arabic only at 5 units.
TAU_ARABIC = {"arabic": {5: 25, 4: 0}, "hebrew": {5: 20, 4: 10}}

# Other names for the subjects above, and English names for listed subjects. Keys are
# in the form that normalize() returns.
ALIASES = {
    "maths": "math", "mathematics": "math", "מתמטיקה": "math",
    "פיזיקה": "physics", "כימיה": "chemistry", "ביולוגיה": "biology",
    "אנגלית": "english", "ספרות": "literature", "ספרות עברית": "literature",
    "hebrew literature": "literature", "היסטוריה": "history",
    "tanakh": "bible", "תנך": "bible",
    "מדעי המחשב": "computer science", "בקרת מכונות": "machine control",
    "אלקטרוניקה ומחשבים": "electronics and computers",
    "מדעי ההנדסה": "engineering sciences", "ביוטכנולוגיה": "biotechnology",
    "מערכות ביוטכנולוגיה": "biotechnology systems",
    "מערכות ביוטכנולוגיות": "biotechnology systems",
    "civics": "אזרחות", "geography": "גיאוגרפיה", "psychology": "פסיכולוגיה",
    "philosophy": "פילוסופיה", "art": "אמנות", "music": "מוסיקה", "dance": "מחול",
    "electronics": "אלקטרוניקה", "accounting": "חשבונאות", "agriculture": "חקלאות",
    "physical education": "חינוך גופני", "communications": "תקשורת",
    "environmental studies": "לימודי הסביבה", "environmental sciences": "מדעי הסביבה",
    "talmud": "תלמוד", "tourism": "תיירות", "jewish thought": "מחשבת ישראל",
    "foreign language": "שפה זרה", "french": "שפה זרה", "צרפתית": "שפה זרה",
}
# Arabic, and Hebrew. Hebrew for Arabic speakers and ordinary Hebrew language are two
# different subjects at the Technion (25 and 20), so a plain "Hebrew" is ambiguous there.
ALIASES.update({s: "arabic" for s in (
    "arabic language", "ערבית", "לשון ערבית", "שפה ערבית", "השפה הערבית",
    "הלשון הערבית", "ערבית למגזר הערבי", "ערבית לדוברי ערבית")})
ALIASES.update({s: "hebrew" for s in (
    "hebrew language", "hebrew expression", "עברית", "לשון עברית", "שפה עברית",
    "השפה העברית", "הבעה עברית", "הלשון העברית", "לשון", "לשון והבעה")})
ALIASES.update({s: "hebrew for arabic speakers" for s in (
    "לשון עברית לדוברי ערבית", "עברית לדוברי ערבית", "עברית למגזר הערבי",
    "hebrew for arab speakers", "hebrew for the arab sector")})

# Subjects that earn the ordinary listed bonus (20 at 5 units, 10 at 4). Final papers
# and the wording variants on the pages are left out: pass their bonus explicitly.
LISTED_AT_BOTH = """
אופטיקה יישומית|אלקטרואופטיקה|אלקטרוניקה|אלקטרוניקה כללית ותקשורת|אמנות|אמנות המחול|
אמנות הקולנוע|אמנות התאטרון|אמנות שימושית|אזרחות|גיאוגרפיה|בזק|בקרת תהליכים|
חינוך גופני|חקלאות|חשבונאות|טכנולוגיה מוכללת|טלקומוניקציה|ידיעת המוסיקה|כימיה טכנולוגית|
לימודי ארץ ישראל|לימודי הסביבה|מדע חישובי|מדעי הבריאות|מדעי הטכנולוגיה|מדעי הסביבה|
מדעי כדור הארץ|מוסיקה|מחול|מחשבים ומערכות|מחשבת ישראל|מחשוב ובקרה|מיקרוביולוגיה|
מינהל וכלכלה|מכונות חום ותרמודינמיקה|מכטרוניקה|מכניקה הנדסית|מערכות אלקטרואופטיות|
מערכות אלקטרוניות|מערכות בקרה ממוחשבות|מערכות בקרת תהליכים|מערכות חשמל|
מערכות פיקוד ובקרה|מערכות תוכנה וחומרה|מערכות תעופה|מערכות תקשורת ומיתוג|ניהול הייצור|
ניהול משאבי אנוש|ניתוח מערכות וארגון קבצים|ספרות התאטרון|עיבוד נתונים אוטומטי|עם ועולם|
פילוסופיה|שפה זרה|תולדות האמנות|תולדות הערבים והאסלאם|תורת המוסיקה|תושבע|
תכנון הנדסי של מבנים|תכנון ותכנות מערכות|תלמוד|תקשורת|תקשורת המונים|תקשורת וחברה|
תרמודינמיקה טכנית
"""
LISTED_TECHNION_ONLY = "פסיכולוגיה|פיזיקה מחקרית|מוסיקה ונגינה"
LISTED_TAU_ONLY = """
גיאולוגיה|דת האסלאם|דת נוצרית|המטוס ומערכותיו|המסוק ומערכותיו|חשמל|מדעי החברה|
מדעי החיים|מורשת דרוזית|מחשבים|מטאורולוגיה|מכניקה|מכשירים ופיקוד|
עולם הערבים והאסלאם|קולנוע|קירור ומיזוג אוויר|תאטרון|תולדות התאטרון|תורת החשמל|
תיירות|תרמודינמיקה
"""


def _names(text: str) -> set:
    return {s.strip() for s in text.replace("\n", "").split("|")}


INSTITUTIONS = {
    "technion": {"five": TECHNION_5U, "four": {},
                 "listed": _names(LISTED_AT_BOTH) | _names(LISTED_TECHNION_ONLY)
                 | {"hebrew"},
                 "unlisted": set(), "label": "the Technion",
                 "page": "admissions.technion.ac.il/calculation-of-the-median-grade/"},
    "tau": {"five": TAU_5U, "four": TAU_4U,
            "listed": _names(LISTED_AT_BOTH) | _names(LISTED_TAU_ONLY) | TECHNOLOGICAL
            | {"hebrew", "hebrew for arabic speakers"},
            # Missing from TAU's list, and 0 in its calculator at 4 and 5 units.
            "unlisted": {"פסיכולוגיה"}, "label": "Tel Aviv University",
            "page": "go.tau.ac.il/he/ba/how-to-calculate"},
}
KEPT_SUBJECTS = {
    None: "Each university has its own list of subjects that cannot be dropped. Check the list "
          "of\nthe university you are applying to.",
    "technion": "The Technion never drops these: mathematics, English, civics, Hebrew expression, "
                "Hebrew for\nArabic speakers, Arabic, literature, history (also under the "
                "names ידיעת העם והמדינה and\nתולדות עם ישראל), Bible, and the heritage and "
                "religion subjects on its list. Jewish thought can\ngo only if there are at "
                "least 2 units of literature. At least 20 units must stay. List:\n"
                "admissions.technion.ac.il/kizad-mehasvim/",
    "tau": "Tel Aviv University never drops these: English, mathematics, civics, at least 2 units "
           "of history\n(or its equivalents), Hebrew expression (Hebrew certificate, "
           "including the external examinees'\nHebrew exam), Arabic (Arabic certificate), and a "
           "foreign language if there is no English at 4 units or "
           "more. Other subjects, literature and Bible\nincluded, can be dropped if at least 20 "
           "units stay. List: go.tau.ac.il/he/ba/how-to-calculate",
}
FINAL_PAPER = {
    "technion": "a final paper earns +20 at 5 units and +10 at 4 at the Technion, if its "
                "subject\nis on the Technion's list, and nothing if it is not. Check the list "
                "at\nadmissions.technion.ac.il/calculation-of-the-median-grade/ and re-run "
                "with that figure\n(name:units:grade:bonus).",
    "tau": "a final paper at Tel Aviv University uses the same table as an exam: at 5 units "
           "+35 for mathematics,\n+25 for English, physics, chemistry, biology, literature, history "
           "and Bible, and for Arabic\nwith an Arabic certificate (+20 with a Hebrew one), "
           "and +20 for other listed subjects;\n"
           "at 4 units +12.5 for mathematics and English and +10 for other listed subjects; "
           "nothing for a subject not on the list. One exception:\na paper done in addition to "
           "the exam, in a subject that earns +25, gets +20. The page does not say\nwhether "
           "the exception also covers 4-unit papers or a mathematics paper beside the exam, so "
           "ask the\nuniversity about those. List: go.tau.ac.il/he/ba/how-to-calculate\n"
           "Then re-run with that figure (name:units:grade:bonus).",
}
# "Final paper" anywhere in the name, in either language ("physics final paper",
# "פיזיקה - עבודת גמר", ע"ג). Matched on the output of _plain(), which drops quote marks.
FINAL_PAPER_NAME = re.compile(
    r"\bfinal (paper|project)s?\b|עבוד(ת|ות) ה?גמר|(^| )עג( |$)")
BONUS_5U_OTHER = 20
BONUS_4U_OTHER = 10

# Used only when no institution is given, with a warning. Computer science is absent on
# purpose: the Technion gives it 25 and TAU 20.
DEFAULT_BONUS_5U = {"math": 30, "arabic": 25,
                    **{s: 25 for s in SCIENCES | HUMANITIES_25}}

SPELLINGS = (("פיסיק", "פיזיק"), ("מוזיק", "מוסיק"), ("אומנות", "אמנות"),
             ("גאוגרפ", "גיאוגרפ"), ("תיאטרון", "תאטרון"), ("איסלאם", "אסלאם"),
             ("מיחשוב", "מחשוב"), ("מיכשור", "מכשור"),
             ("אלקטרו אופט", "אלקטרואופט"))


def _plain(subject: str) -> str:
    """Lower case, one spelling, no quote marks or dashes."""
    key = subject.strip().lower()
    for mark in "\"'`()\u05f3\u05f4\u2018\u2019\u201c\u201d":
        key = key.replace(mark, "")
    for dash in "-\u05be\u2013\u2014_":
        key = key.replace(dash, " ")
    key = " ".join(key.split())
    for old, new in SPELLINGS:
        key = key.replace(old, new)
    return key


def normalize(subject: str) -> str:
    """One key per subject: spelling variants, quote marks and other names removed."""
    key = _plain(subject)
    return ALIASES.get(key, key)


# Notes about uncertain figures. Filled when one is used, and printed after the result.
_notes = []


def _add_note(text: str) -> None:
    if text not in _notes:
        _notes.append(text)


def _our_reading(text: str) -> None:
    """The Technion's page does not settle the question and we chose a reading."""
    _add_note(f"{text}\nThis is our reading, not a Technion rule. Confirm with the Technion.")


def _calculator_only(subject: str, units: int, bonus: float, label: str) -> None:
    figure = f"+{bonus}" if bonus else "no bonus"
    _add_note(f"the figure used for {units}-unit {subject} ({figure}) was seen only in the online "
              f"calculator\nof {label} (24.12.2026). It is not a published rule. Confirm with {label}.")


def _print_notes() -> None:
    for text in _notes:
        print(f"\nNote: {text}")


def _stop(message: str) -> None:
    print(f"Error: {message}")
    sys.exit(1)


def get_bonus_points(grade: float, units: int, subject: str = "", override=None,
                     institution: str = None, certificate: str = None) -> float:
    """Per-institution flat bonus, gated at grade >= 60. Covers 5 AND 4 units.

    `override` (from --bonus) always wins. Otherwise `institution` selects a
    transcribed table, and a name that is not in it stops the run. With neither, a
    generic table is used and a warning is emitted, because no national bonus table
    exists. The bonus is NOT tiered by score.
    """
    if grade < MIN_GRADE_FOR_BONUS or units not in (4, 5):
        return 0
    if override is not None:
        return override
    key = normalize(subject)
    if institution and FINAL_PAPER_NAME.search(_plain(subject)):
        _stop(FINAL_PAPER[institution])

    if institution == "tau" and key == "arabic":
        if certificate is None:
            _stop(
                "at Tel Aviv University the bonus for Arabic depends on the "
                "Bagrut certificate.\n"
                "  Arabic certificate: +25 at 5 units, nothing at 4 units.\n"
                "  Hebrew certificate: +20 at 5 units, +10 at 4 units.\n"
                "(The 4-unit figures are from TAU's calculator. Its rules page lists "
                "Arabic only at 5 units.)\n"
                "Ask which certificate it is and re-run with --certificate arabic "
                "or --certificate hebrew."
            )
        bonus = TAU_ARABIC[certificate][units]
        if units == 4:
            _calculator_only("Arabic", units, bonus, INSTITUTIONS["tau"]["label"])
            _add_note("Tel Aviv University's rules page lists Arabic only at 5 units. Read "
                      "literally, 4-unit Arabic\ngets no bonus. Ask the university.")
        return bonus

    if institution == "technion" and key == "hebrew" and units == 5:
        if certificate is None:
            _stop(
                "at the Technion 5-unit Hebrew for Arabic speakers earns +25 and "
                "5-unit ordinary Hebrew language earns +20.\n"
                "Ask which one it is and re-run with --certificate arabic (Hebrew for "
                "Arabic speakers)\nor --certificate hebrew (ordinary Hebrew language)."
            )
        if certificate == "arabic":
            key = "hebrew for arabic speakers"
        _our_reading(f"the certificate language ({certificate}) was used to decide which "
                     f"Hebrew subject this is.")

    if institution:
        tbl = INSTITUTIONS[institution]
        if institution == "technion" and _plain(subject) in ("french", "צרפתית"):
            _our_reading("French was treated as the listed subject \"foreign language\" "
                         "(שפה זרה).")
        if key in tbl["unlisted"]:
            print(f"Note: '{subject}' is not on the bonus list of {tbl['label']}, so it "
                  f"earns no bonus there.", file=sys.stderr)
            return 0
        if key not in tbl["five"] and key not in tbl["listed"]:
            _stop(
                f"'{subject}' is not a subject name this script knows for "
                f"{tbl['label']}.\n"
                f"Look for it on the list at {tbl['page']}\n"
                f"  On the list: usually +{BONUS_5U_OTHER} at 5 units, "
                f"+{BONUS_4U_OTHER} at 4. Not on the list: 0.\n"
                + ("Some names appear only in the Technion's calculator, so check there too: "
                   "admissions.technion.ac.il/sekem-calculator/\n"
                   if institution == "technion" else "")
                + "Then re-run with that figure: --bonus, or a fourth field in "
                "--subjects (name:units:grade:bonus)."
            )
        if units == 5:
            return tbl["five"].get(key, BONUS_5U_OTHER)
        if institution == "technion" and key not in tbl["listed"] | TECHNION_ALSO_LISTED:
            _calculator_only(subject, units, BONUS_4U_OTHER, tbl["label"])
        return tbl["four"].get(key, BONUS_4U_OTHER)

    if units == 4:
        print(
            f"Note: 4-unit bonuses differ sharply by institution (Tel Aviv University "
            f"pays 12.5 for 4-unit English and maths, the Technion 10 for its listed "
            f"group). Pass --institution or --bonus; 0 assumed for '{subject}'.",
            file=sys.stderr,
        )
        return 0
    if key not in DEFAULT_BONUS_5U:
        print(
            f"Note: '{subject}' is not in the built-in bonus table, so the generic "
            f"+{BONUS_5U_OTHER} was used. Pass --bonus with your target "
            f"university's exact figure.",
            file=sys.stderr,
        )
    if key == "arabic":
        print(
            "Note: Arabic at 5 units is +25 at the Technion. At Tel Aviv University "
            "it is +25 with an Arabic certificate and +20 with a Hebrew certificate.",
            file=sys.stderr,
        )
    print(
        "Note: no institution given, so a GENERIC bonus table was used. No national "
        "table exists. Re-run with --institution technion|tau or --bonus.",
        file=sys.stderr,
    )
    return DEFAULT_BONUS_5U.get(key, BONUS_5U_OTHER)


def technion_combination(subjects: list[dict]) -> list[int]:
    """Positions of the two subjects that earn 30 beside 5-unit mathematics.

    Mathematics plus two sciences, or one science and one recognised technological
    subject, all at 5 units and grade 60 or above. The Technion's calculator raises only
    two subjects, even when more qualify. A bonus of 30 typed by hand counts as one of the
    two. A row with any other typed bonus keeps it and is left out, mathematics included
    (a final paper does not count towards the combination).
    """
    ok = [(i, normalize(s["name"]), s.get("bonus")) for i, s in enumerate(subjects)
          if s["units"] == 5 and s["grade"] >= MIN_GRADE_FOR_BONUS]
    ok = [row for row in ok if row[1] in SCIENCES | TECHNOLOGICAL | {"math"}]

    def pick(rows):
        """A science first, then the other qualifying subjects, each subject once."""
        if not any(k == "math" for _, k, _ in rows):
            return []
        distinct = {}
        # Stable sort: a typed 30 comes before the rows with no typed bonus.
        for i, k, bonus in sorted(rows, key=lambda row: row[2] != 30):
            distinct.setdefault(k, (i, bonus))
        typed = [i for k, (i, bonus) in distinct.items() if k != "math" and bonus == 30]
        science = [i for k, (i, _) in distinct.items() if k in SCIENCES]
        other = [i for k, (i, _) in distinct.items() if k in TECHNOLOGICAL]
        if not science or len(science) + len(other) < 2:
            return []
        if len(typed) >= 2:
            return typed + [i for i in science + other if i not in typed]
        if typed and typed[0] in other:
            return [science[0], typed[0]] + science[1:] + [i for i in other if i != typed[0]]
        return science + other

    group = pick([row for row in ok if row[2] in (None, 30)])
    blocked = []
    if not group:
        used = pick(ok)[:2] + [i for i, k, _ in ok if k == "math"]
        blocked = [subjects[i]["name"] for i in used
                 if subjects[i].get("bonus") not in (None, 30)] if len(used) > 2 else []
        if blocked:
            _add_note(f"the bonus you typed for {', '.join(blocked)} was used as it is, so the "
                      f"Technion's +30 for a\nscience/technology combination was not applied. "
                      f"If this is a Bagrut exam and not a final\npaper, run again without a "
                      f"typed bonus.")
    stray = [s["name"] for i, s in enumerate(subjects) if s.get("bonus") == 30 and i not in group
             and s["units"] in (4, 5) and s["grade"] >= MIN_GRADE_FOR_BONUS
             and normalize(s["name"]) != "math"]
    if stray and not blocked:
        _add_note(f"you typed +30 for {', '.join(stray)}, and it was used as typed. The "
                  f"Technion gives +30 to a\nsubject other than mathematics only in a "
                  f"combination: 5-unit mathematics with two sciences, or with\none science "
                  f"and one recognised technological subject, all at 5 units and a grade of "
                  f"60 or above.\nThe subjects you entered do not make one with it.")
    typed_30 = [i for i in group if subjects[i].get("bonus") == 30]
    valid = any(normalize(subjects[i]["name"]) in SCIENCES for i in group[:2])
    if len(typed_30) > 2 or (group and not valid):
        _add_note(f"you typed +30 for {', '.join(subjects[i]['name'] for i in typed_30)}, and it "
                  f"was used as typed. The typed +30\nis right for two subjects only, and at "
                  f"least one of them must be physics, chemistry or biology.")
    left = [subjects[i]["name"] for i in group[2:] if i not in typed_30]
    if left and valid:
        _our_reading(f"more than two subjects qualify for the +30 combination. It was given "
                     f"to two, as in the\nTechnion's calculator, and not to: "
                     f"{', '.join(left)}.")
    return group[:2] if valid else []


def _check_repeated(subjects: list[dict]) -> None:
    """An exam and a final paper in one subject are different rows with different bonuses."""
    seen = set()
    for s in subjects:
        key = normalize(s["name"])
        if s.get("bonus") is not None or s["units"] < 4 or key == "שפה זרה":
            continue
        if key in seen:
            _stop(f"'{s['name']}' was entered twice. If one of them is a final paper, look up "
                  f"its bonus and type it\nas a fourth field (name:units:grade:bonus). It does "
                  f"not count as another subject\nin the Technion's +30 combination.")
        seen.add(key)


def _check_technion_minimum(subjects: list[dict]) -> None:
    """The Technion computes a best average only for a certificate that meets its minimum."""
    labels = {"math": "mathematics", "english": "English"}
    short = [f"{s['units']}-unit {labels[normalize(s['name'])]}" for s in subjects
             if normalize(s["name"]) in labels and s["units"] < 4]
    if short:
        _stop(
            f"{' and '.join(short)} {'does' if len(short) == 1 else 'do'} not meet the "
            f"minimum for the Technion, so no average was computed.\n"
            f"The Technion requires at least 4 units of mathematics and 4 of English, "
            f"for every track.\n"
            f"See admissions.technion.ac.il/acceptable-matriculations/"
        )


def _is_math_paper(name: str) -> bool:
    """A mathematics final paper, in either language and word order."""
    plain = _plain(name)
    return bool(FINAL_PAPER_NAME.search(plain)) and bool(
        re.search(r"\bmath(s|ematics)?\b|מתמטיקה", plain))


def calculate_weighted_average(subjects: list[dict], institution: str = None,
                               certificate: str = None) -> dict:
    """
    Calculate Bagrut weighted average with bonus points.

    subjects: list of dicts with keys: name, units, grade
    Returns dict with average details.
    """
    total_weighted = 0
    total_units = 0
    counted_units = 0
    details = []

    if institution:
        _check_repeated(subjects)
    if institution == "technion":
        _check_technion_minimum(subjects)
    combination = technion_combination(subjects) if institution == "technion" else []
    for index, subj in enumerate(subjects):
        name = subj["name"]
        units = subj["units"]
        grade = subj["grade"]
        bonus = get_bonus_points(grade, units, name, subj.get("bonus"), institution,
                                 certificate)
        if index in combination:
            bonus = 30
        grade_with_bonus = grade + bonus

        paper = _is_math_paper(name) or (normalize(name) == "math" and subj.get("bonus")
                                         not in (None, 30))
        doubled = (institution == "technion" and units in (4, 5)
                   and (paper or normalize(name) == "math"))
        if doubled and paper:
            _our_reading(f"the row '{name}' has the bonus of a final paper, and its units were "
                         f"counted double like the\nmathematics exam. The page does not say "
                         f"whether a final paper in mathematics counts double.")
        weight = units * 2 if doubled else units
        total_weighted += grade_with_bonus * weight
        total_units += units
        counted_units += weight

        details.append({
            "name": name,
            "units": units,
            "grade": grade,
            "bonus": bonus,
            "grade_with_bonus": grade_with_bonus,
        })

    average = _round_half_up(total_weighted / counted_units, 2) if counted_units > 0 else 0

    return {
        "average": average,
        "total_units": total_units,
        "counted_units": counted_units,
        "subjects": details,
        "combination": [subjects[i]["name"] for i in combination],
    }


def calculate_sekhem(
    bagrut_avg: float,
    psychometric: float,
    bagrut_weight: float = 40,
    psychometric_weight: float = 60,
) -> dict:
    """
    Calculate estimated university admission score (sekhem).

    Uses a normalized scale where both components are brought to a 0-100 range
    and then weighted.
    """
    _check_range(bagrut_avg, 0, 200, "bagrut average")
    _check_range(psychometric, PET_MIN, PET_MAX, "psychometric score")
    _check_range(bagrut_weight, 0, 100, "bagrut weight")
    _check_range(psychometric_weight, 0, 100, "psychometric weight")
    if abs(bagrut_weight + psychometric_weight - 100) > 0.01:
        _stop(f"the two weights must add up to 100 (got {bagrut_weight} + "
              f"{psychometric_weight}).")
    psychometric_normalized = (psychometric / 800) * 100
    sekhem = _round_half_up(
        (bagrut_avg * bagrut_weight / 100)
        + (psychometric_normalized * psychometric_weight / 100),
        2,
    )

    return {
        "sekhem": sekhem,
        "bagrut_avg": bagrut_avg,
        "bagrut_weight": bagrut_weight,
        "psychometric": psychometric,
        "psychometric_normalized": _round_half_up(psychometric_normalized, 2),
        "psychometric_weight": psychometric_weight,
    }


def parse_subjects(subjects_str: str) -> list[dict]:
    """Parse subjects like 'math:5:88,english:5:92:25,history:3:78'.

    Format: name:units:grade[:bonus]. The optional 4th field is the exact
    university bonus for that subject; if omitted, the institution's table is used.
    """
    subjects = []
    for item in subjects_str.split(","):
        parts = item.strip().split(":")
        if len(parts) not in (3, 4):
            print(f"Error: Invalid subject format '{item}'. Use name:units:grade[:bonus]")
            sys.exit(1)
        units = _number(parts[1], f"units for '{parts[0]}'")
        if units not in VALID_UNITS:
            print(f"Error: '{parts[0]}' has {units:g} units; must be one of {VALID_UNITS}.")
            sys.exit(1)
        units = int(units)
        grade = _check_range(_number(parts[2], f"grade for '{parts[0]}'"),
                             GRADE_MIN, GRADE_MAX, f"grade for '{parts[0]}'")
        bonus = None
        if len(parts) == 4:
            label = f"bonus for '{parts[0]}'"
            bonus = _check_bonus(_number(parts[3], label), label)
        subjects.append({
            "name": parts[0],
            "units": units,
            "grade": grade,
            "bonus": bonus,
        })
    return subjects


def main():
    parser = argparse.ArgumentParser(
        description="Bagrut & Psychometric Calculator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Calculate the grade of one questionnaire:
    %(prog)s --mode subject --exam 82 --magen 90 --exam-weight 70
    %(prog)s --mode subject --exam 78 --magen 85 --exam-weight 50   (mathematics)

  Calculate Bagrut weighted average:
    %(prog)s --mode average --subjects "math:5:88,english:5:92,history:3:78,bible:3:80"

  Estimate university admission score (sekhem):
    %(prog)s --mode sekhem --bagrut-avg 95.5 --psychometric 680 --bagrut-weight W --psychometric-weight W

  Check bonus points for a grade:
    %(prog)s --mode bonus --grade 88 --units 5
        """,
    )

    parser.add_argument(
        "--mode",
        choices=["subject", "average", "sekhem", "bonus"],
        required=True,
        help="Calculation mode",
    )
    parser.add_argument("--exam", type=float, help="Exam score (for subject mode)")
    parser.add_argument("--magen", type=float, help="Magen score (for subject mode)")
    parser.add_argument(
        "--exam-weight",
        type=float,
        help="Exam weight in percent for this questionnaire (subject mode). Most papers "
             "are 70, most mathematics papers are 50. Without it 70 is used, or 50 with --subject math.",
    )
    parser.add_argument(
        "--subjects",
        type=str,
        help='Subjects as "name:units:grade,..." (for average mode)',
    )
    parser.add_argument(
        "--bagrut-avg", type=float, help="Bagrut average (for sekhem mode)"
    )
    parser.add_argument(
        "--psychometric", type=float, help="Psychometric score (for sekhem mode)"
    )
    parser.add_argument(
        "--bagrut-weight",
        type=float,
        help="Bagrut weight in sekhem. REQUIRED: there is no default, because "
             "there is no national split.",
    )
    parser.add_argument(
        "--psychometric-weight",
        type=float,
        help="Psychometric weight in sekhem. REQUIRED, see --bagrut-weight.",
    )
    parser.add_argument(
        "--institution",
        choices=sorted(INSTITUTIONS),
        help="Which institution's published bonus table to use (technion or tau). "
             "Without it a generic table is used and a warning is printed.",
    )
    parser.add_argument(
        "--certificate",
        choices=sorted(TAU_ARABIC),
        help="Language of the Bagrut certificate (arabic or hebrew). Needed for Arabic "
             "with --institution tau, and for 5-unit Hebrew with --institution technion.",
    )
    parser.add_argument("--grade", type=float, help="Grade (for bonus mode)")
    parser.add_argument("--units", type=int, help="Study units (for bonus mode)")
    parser.add_argument("--subject", type=str, help="Subject name (bonus mode: picks the bonus; subject mode: most mathematics papers are 50/50)")
    parser.add_argument("--bonus", type=float, help="Exact university bonus for the subject (overrides the typical value)")

    args = parser.parse_args()
    if args.bonus is not None:
        _check_finite(args.bonus, "--bonus")
        _check_bonus(args.bonus, "--bonus")

    if args.certificate and not args.institution:
        print("Note: --certificate has no effect without --institution technion|tau.",
              file=sys.stderr)

    if args.mode == "subject":
        if args.exam is None or args.magen is None:
            parser.error("--exam and --magen are required for subject mode")
        weight = args.exam_weight
        if weight is None:
            weight = 50 if normalize(args.subject or "") == "math" else 70
        grade = calculate_subject_grade(args.exam, args.magen, weight)
        print(f"\nQuestionnaire Grade Calculation")
        print(f"{'='*40}")
        print(f"Exam score:      {args.exam}")
        print(f"Magen score:     {args.magen}")
        print(f"Formula:         ({args.exam} x {weight / 100:g}) + "
              f"({args.magen} x {1 - weight / 100:g})")
        print(f"Grade:           {grade} (this questionnaire)")
        if args.exam_weight is None:
            print(f"\nNote: no --exam-weight was given, so {weight}/{100 - weight} was used. "
                  "The weights depend on the paper:"
                  "\nmost are 70/30, most mathematics papers are 50/50 (--exam-weight 50), and"
                  "\ncomputer science 899271 is 60/40. Check the paper's number in the Ministry's"
                  "\nquestionnaire booklet, and ask whether a relief applied to that exam session.")
        print("\nNote: this is the grade of ONE questionnaire. Mathematics, English and"
              "\nother subjects have several, combined on the Ministry's weights, and some"
              "\nsubjects also have a part graded only by the school. Ask the school"
              "\nbefore treating it as the final subject grade.")

    elif args.mode == "average":
        if args.subjects is None:
            parser.error("--subjects is required for average mode")
        subjects = parse_subjects(args.subjects)
        result = calculate_weighted_average(subjects, args.institution,
                                            args.certificate)
        print(f"\nBagrut Weighted Average Calculation")
        print(f"{'='*60}")
        print(
            f"{'Subject':<15} {'Units':>5} {'Grade':>6} {'Bonus':>6} {'With Bonus':>11}"
        )
        print(f"{'-'*60}")
        for s in result["subjects"]:
            print(
                f"{s['name']:<15} {s['units']:>5} {s['grade']:>6.1f} "
                f"{s['bonus']:>+6.1f} {s['grade_with_bonus']:>11.1f}"
            )
        print(f"{'-'*60}")
        print(f"Total units:         {result['total_units']}")
        if result["counted_units"] != result["total_units"]:
            print(f"Units counted:       {result['counted_units']} (the Technion counts "
                  f"4 and 5 unit\n                     mathematics double, except for "
                  f"architecture and landscape architecture)")
        print(f"Weighted average:    {result['average']}")
        if result["combination"]:
            print(f"\nScience/technology combination: {' and '.join(result['combination'])}"
                  f" get the Technion's\n+30 (two subjects beside 5-unit mathematics, "
                  f"exams only, not final papers).")
        print(
            "\nNote: this averages EVERY subject you entered. Universities compute a"
            "\nbest average: they drop some subjects that lower it, may cap it (117 at Tel"
            "\nAviv, 119 at the Technion), and the Technion counts mathematics double (use"
            "\n--institution technion)."
            "\nThe university's figure can be higher or lower."
        )
        print(f"\n{KEPT_SUBJECTS[args.institution]}")
        if args.institution == "tau":
            print(
                "\nTwo more Tel Aviv rules are not computed here:"
                "\n- External examinees: the university adds 2 points to the average. They are"
                "\n  not added here. Its page does not make clear whether weak subjects are"
                "\n  dropped first, so ask the university."
                "\n- Hebrew expression (הבעה עברית) at 3 units counts as 2 units when that"
                "\n  gives a higher average. Its online calculator did not do this in our test"
                "\n  (24.12.2026), so ask the university."
            )

    elif args.mode == "sekhem":
        if args.bagrut_avg is None or args.psychometric is None:
            parser.error(
                "--bagrut-avg and --psychometric are required for sekhem mode"
            )
        if args.bagrut_weight is None or args.psychometric_weight is None:
            parser.error(
                "--bagrut-weight and --psychometric-weight are REQUIRED and have no "
                "defaults. There is no national bagrut/psychometric split: Tel Aviv "
                "University states its formula changes yearly and uses a linear "
                "transformation, and the Technion publishes 0.5 x best average + "
                "0.075 x psychometric - 19 for most tracks. Whatever you pass is YOUR assumption, not an "
                "institutional figure. Use the institution's own calculator for a "
                "real number."
            )
        result = calculate_sekhem(
            args.bagrut_avg,
            args.psychometric,
            args.bagrut_weight,
            args.psychometric_weight,
        )
        print(f"\nSekhem estimate on YOUR assumed weighting (not an institutional figure)")
        print(f"{'='*50}")
        print(f"Bagrut average:          {result['bagrut_avg']}")
        print(f"Bagrut weight:           {result['bagrut_weight']}%")
        print(f"Psychometric score:      {result['psychometric']}")
        print(
            f"Psychometric normalized: {result['psychometric_normalized']} (out of 100)"
        )
        print(f"Psychometric weight:     {result['psychometric_weight']}%")
        print(f"{'-'*50}")
        print(f"Estimated Sekhem:        {result['sekhem']}")
        print(
            "\nNote: this is a rough orientation figure ONLY, on a scale no university"
            "\nuses. Tel Aviv University states its formula changes yearly and uses a"
            "\nlinear transformation; for most tracks the Technion publishes"
            "\n0.5 x best average + 0.075 x psychometric - 19. Use the target institution's own sekhem calculator."
        )

    elif args.mode == "bonus":
        if args.grade is None or args.units is None:
            parser.error("--grade and --units are required for bonus mode")
        _check_range(args.grade, GRADE_MIN, GRADE_MAX, "grade")
        if args.units not in VALID_UNITS:
            print(f"Error: units must be one of {VALID_UNITS} (got {args.units}).")
            sys.exit(1)
        bonus = get_bonus_points(args.grade, args.units, args.subject or "",
                                 args.bonus, args.institution, args.certificate)
        print(f"\nBonus Points Calculation")
        print(f"{'='*40}")
        print(f"Grade:           {args.grade}")
        print(f"Units:           {args.units}")
        print(f"Subject:         {args.subject or '(generic)'}")
        print(f"Institution:     {args.institution or '(none given)'}")
        print(f"Bonus points:    +{bonus}")
        print(f"Grade for avg:   {args.grade + bonus}")
        if args.grade < MIN_GRADE_FOR_BONUS:
            print(f"\nNote: grade is below {MIN_GRADE_FOR_BONUS}, so no bonus is awarded.")
        if args.units not in (4, 5):
            print(f"\nNote: bonuses are awarded for 5-unit subjects and, at a lower "
                  f"rate, for some 4-unit subjects. {args.units} units earns nothing.")
        if args.bonus is None and args.institution is None:
            print("\nNote: bonuses are flat per subject and vary by university, and")
            print("there is no national table: 5-unit English is +25 at both the")
            print("Technion and Tel Aviv University, while 5-unit maths is +30 at the")
            print("Technion and +35 at TAU. Pass --institution or --bonus.")

    _print_notes()


if __name__ == "__main__":
    main()
