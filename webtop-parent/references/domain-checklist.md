# Domain coverage checklist: webtop-parent

Generated: 2026-11-29. Public sources: Webtop Zendesk (parent/student help) and smartschool.co.il product pages. Operational quirks (cookie/password button, menu-only notifications, stale list) were confirmed in a read-only parent session on 2026-11-29 without recording student names or homework text in this repo.

## Must cover (core)

- [ ] Product identity: Webtop / וובטופ by Smart School; parent site `webtop.smartschool.co.il`.
- [ ] Browser-only: no public homework API; stop if the agent cannot drive a browser.
- [ ] Parent login, not student Ministry SSO.
- [ ] Read-only: never שמירה, שליחה, מחיקה, בקשת הצדקה, אישורי הורים.
- [ ] Privacy: no passwords, cookies, student names, class codes or school names in skill files or evidence snippets.
- [ ] Menu-only navigation; deep link to notifications returns access denied.
- [ ] כרטיס תלמיד → נושאי שיעור ושיעורי בית for the current week (לוח השנה if needed).
- [ ] אירועי שיעור for חיזוקים / lesson-event notes.
- [ ] התראות last; wait for full load; stale-list guard (newest date vs today; re-open + refresh).
- [ ] Merge sources; dedupe by date + subject + text; report only what is new.
- [ ] School-controlled tiles: skip missing categories; do not invent data.
- [ ] Multi-child accounts: ask which student unless the parent named one or asked for all.

## Out of scope (explicit)

- Mashov (משוב) and other school systems: different product; this skill does not apply.
- Sending mail (תיבת הודעות), parent signatures, surveys, attendance justifications.
- Grades, bagrut scores, timetable planning, class phone book, learning spaces, forums.
- Changing push-notification settings.
- Teacher or admin Webtop workflows.

## Known gaps (do not invent)

- Exact leftover URL that returns access denied is session-specific; instruct menu-only navigation rather than a path.
- Event-type dictionaries vary by school; חיזוקים may appear under another event label. Report the label on screen.
- Hebrew menu wording can differ slightly between mobile app help and desktop (אירועי שיעור vs אירועים בשיעור). Prefer the label visible in the live desktop session.
- Cloudflare and cookie-banner copy may change; wait, do not script around an undocumented token.
