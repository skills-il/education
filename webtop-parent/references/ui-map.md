# Webtop UI map (parent, desktop)

Labels from Smart School's Hebrew help (Zendesk). The school decides which tiles a parent sees. English glosses are for the agent; click the Hebrew control.

Site: `https://webtop.smartschool.co.il`

## Sign-in

| Hebrew | Gloss | Action |
|--------|-------|--------|
| אשר cookies | Cookie banner | Accept first. Until then כניסה and SSO stay disabled (verified on the live login page 2026-11-29) |
| שם משתמש / סיסמה | Username / password | Required fields. כניסה stays disabled until the password field has a value; re-fill after cookies if needed |
| כניסה | Sign in | Parent path |
| הזדהות משרד החינוך | Ministry SSO | Students only. Do not use for a parent check |

## Menu (use these; do not paste deep links)

| Hebrew | Gloss | v1 |
|--------|-------|----|
| כרטיס תלמיד | Student card | Open first for homework and events |
| נושאי שיעור ושיעורי בית | Lesson topics and homework | Read current week; calendar = לוח השנה |
| אירועי שיעור | Lesson events | Read חיזוקים and note-like event types |
| התראות / קבלת התראות | Notifications | Open last; wait for full load; stale-date guard |
| הערת מחנך/ת | Homeroom teacher notes | Optional if exposed |
| הערות מעקב | Follow-up notes | Optional if exposed |
| תיבת הודעות / הודעות | Inbox | Out of v1 (do not send) |
| מערכת שעות | Timetable | Out of v1 except incidental text |
| ציונים שוטפים / תקופתיים | Grades | Out of v1 |

Empty state on note tiles: `לא נמצאו נתונים להצגה`.

## Never click (write actions)

| Hebrew | Why |
|--------|-----|
| שמירה | Saves settings or forms |
| שליחה | Sends a message or justification |
| מחיקה | Deletes |
| בקשת הצדקה | Attendance excuse; changes the account |
| אישורי הורים | Parent signature |
| התראות בדחיפה (Push) settings save | Changes notification preferences |

## Homework screen

Zendesk: this view shows topics taught, homework given, or whether the lesson was cancelled. Move dates with **לוח השנה**.

## Lesson events screen

Event types include late / absent (איחור, חיסור) and other types the school enables. For v1 collect reinforcements (חיזוקים) and teacher-note text. Do not file justifications.
