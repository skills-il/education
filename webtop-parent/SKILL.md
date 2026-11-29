---
name: webtop-parent
description: "Reads homework, teacher notes, reinforcements and notifications from the Webtop (SmartSchool) parent portal in read-only mode. Signs in with the user's saved parent login, opens כרטיס תלמיד then נושאי שיעור ושיעורי בית, אירועי שיעור and התראות through the on-screen menu, checks that the notifications list is not stale, and reports only what is new. Use when the user asks to check Webtop, וובטופ, SmartSchool, שיעורי בית, התראות, חיזוקים, כרטיס תלמיד or a child's school homework. Do NOT use for Mashov, sending messages, signing parent forms, requesting attendance justifications, or changing anything in the account."
license: MIT
compatibility: "Requires a browser-capable agent (Cursor browser tools, computer use, or equivalent). There is no public homework API. Agents without a browser must stop and say so."
---

# Webtop for parents

## Problem

Israeli parents check Webtop (וובטופ, by Smart School) for homework, teacher notes and reinforcements. The Hebrew UI, cookie banner, session expiry and a stale notifications list make a naive "open the site and look" pass miss today's work. This skill is the read-only procedure: menu navigation only, two sources merged, never conclude from the student card alone.
This skill can be used to help AI assistants to check for homeworks and update you proactively.

## Safeguards

Run these before any click that is not login or menu navigation:

1. **Read-only.** Never click שמירה, שליחה, מחיקה, בקשת הצדקה, אישורי הורים, or any parent-signature / form-submit control. If a dialog asks to save or send, cancel.
2. **No secrets in the skill, the chat log extras, or files.** Credentials stay in the user's password manager or agent login store. Never write the password, cookies or a session token into a file. Never name a specific saved-login label from a private runbook.
3. **No extra PII in the report.** Report date, subject and the homework or note text. Do not copy classmate lists, phone numbers from ספר טלפונים, ID numbers, or the school's full internal identifiers. Examples in this skill use "the parent" and "the selected student" only.
4. **Hand back on a human gate.** If Cloudflare does not pass, 2FA appears, the password is wrong, or student selection is ambiguous and the parent did not name a child, stop and ask the parent to take over.
5. **No browser, no run.** If you cannot drive a real browser, say that and stop. Do not invent homework.

School-controlled visibility: the school chooses which כרטיס תלמיד tiles parents see. A missing tile is not a failure; skip it and say so.

## Instructions

### Step 1: Confirm a browser and a parent login

Need: `https://webtop.smartschool.co.il`, a **parent** username and password (from the school, not Ministry of Education student SSO), and which child to check if the account has more than one.

Parents sign in with the school-issued account. Student SSO (הזדהות אחידה) is for students only. Consult [references/ui-map.md](references/ui-map.md) for labels.

### Step 2: Open the site and sign in

1. Open `https://webtop.smartschool.co.il` (redirects to `/account/login`).
2. Accept the cookie banner (**אשר cookies**). Until that is accepted, **כניסה**, **הזדהות משרד החינוך** and SMS/email sign-in stay disabled.
3. If a Cloudflare check appears, wait. Do not hammer refresh.
4. Fill the saved parent username and the password field. **כניסה** stays disabled until the password field has a value; after cookies, fill it **again** if the button is still disabled, then click **כניסה**. Do not use **הזדהות משרד החינוך** for a parent check.
5. Start a **fresh sign-in at the beginning of every check**. Sessions expire.

### Step 3: Choose the student

Select the child the parent named. If several students appear and the parent did not say which, ask. Do not guess.

### Step 4: Read this week's homework

Navigate **only through the on-screen menu**. A direct URL to notifications returns access denied.

1. Open **כרטיס תלמיד** (side menu).
2. Choose the current school year if asked.
3. Open **נושאי שיעור ושיעורי בית**.
4. Read the **current week**: lesson topic and homework per lesson. If the week is wrong, use the **לוח השנה** control.

This screen also shows cancelled lessons. Record homework text; skip empty rows.

### Step 5: Read lesson events for reinforcements

From כרטיס תלמיד open **אירועי שיעור**. Collect **חיזוקים** (positive reinforcements) and teacher notes that appear as event types. You may sort by date or subject. **Do not** open בקשת הצדקה or שליחה.

If the tile is hidden, skip it.

### Step 6: Read notifications last

1. Open **התראות** (also documented as **קבלת התראות**) from the menu.
2. Wait until the list has **fully loaded**.
3. Read the date of the **newest** item.
4. **Stale-list guard:** if that date is older than today, the list may be cached. Re-open התראות from the menu, refresh the page, wait for load, and only then conclude. Never report "nothing new" from the student-card view alone.

A check that skipped this step concluded "nothing new" and missed the same morning's homework notices. The date check is the fix.

Teacher notes (**הערות**) may also sit under **הערת מחנך/ת** or **הערות מעקב** if those tiles are exposed. Open them after homework if present; skip if hidden or empty ("לא נמצאו נתונים להצגה").

### Step 7: Merge and report

1. Homework from **נושאי שיעור ושיעורי בית**.
2. Reinforcements and lesson-event notes from **אירועי שיעור**.
3. Notifications and remaining notes from **התראות** (and מחנך / מעקב tiles if used).
4. Drop duplicates by date + subject + text.
5. Report **only what is new** relative to what the parent already heard this session, or the current week if this is the first check.

Stay read-only. Close the session without saving UI state that would send a form.

## Report format

Match the parent's language (Hebrew if they wrote in Hebrew):

```markdown
## Webtop check (date: YYYY-MM-DD)

Student: the selected student (do not add class or school unless the parent already used those words)

Stale-list re-checked: yes / no (yes if the newest notification was older than today and you refreshed)

### Homework
- YYYY-MM-DD — subject — text

### Teacher notes
- YYYY-MM-DD — subject or teacher role — text

### Reinforcements
- YYYY-MM-DD — subject — text

### Other new notifications
- YYYY-MM-DD — type — text

If a section is empty, write "none found" for that section, not "nothing new" for the whole check.
```

Do not paste screenshots into files. Do not dump the full notifications table.

## Examples

### Example 1: Daily homework check

User says: "Open webtop and check for my kid's homework"

Result: Sign in as the parent, select the student they named, read this week's נושאי שיעור ושיעורי בית, open התראות last, apply the stale-list guard, merge with אירועי שיעור, reply with the report template in Hebrew.

### Example 2: Several children

User says: "Check Webtop homework"

Result: If the account shows more than one student and the parent did not name one, ask which child, then run the same read-only path. Do not check every child unless they asked for all.

## Troubleshooting

### Error: Login button stays disabled

Cause: Cookie banner accepted, password field not re-filled.
Solution: Fill the password field again, then click sign-in. Do not reload in a loop.

### Error: Access denied on notifications

Cause: Direct URL to the notifications page.
Solution: Go back and open התראות from the on-screen menu only.

### Error: Notifications look empty or old

Cause: Stale cached list. A check on 29 Nov 2026 read an old list, said nothing was new, and missed that morning's homework notices.
Solution: Compare the newest item's date to today. If older, re-open התראות from the menu, refresh, wait for full load. Still empty after that: report homework from the student card and say notifications had no items dated today.

### Error: A tile is missing

Cause: The school did not expose that כרטיס תלמיד category.
Solution: Skip it. Name the missing tile. Do not invent grades, notes or homework.


### Error: Getting 403 error when trying to enter the site

Cause: The site blocks non Israeli IPs
Solution: Use an Israeli VPN or server.

## Additional resources

- Menu labels and never-click controls: [references/ui-map.md](references/ui-map.md)
- Scope and gaps: [references/domain-checklist.md](references/domain-checklist.md)
