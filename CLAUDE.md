# LinkedIn assistant

Rules: /mnt/project-files/linkedin-stats/plans/outreach_rules.md.

## Watchdog
Use the `vagthund` subagent (.claude/agents/vagthund.md) at the start and end of every LinkedIn session and whenever a scheduled task fails, is missed, uses stale data, or approval pickup looks wrong. It self-heals, logs fixes in linkedin-stats/logs, and only mails Michael when he must act.

## Replies from recipients (locked 29/11-2026, outreach_rules.md §76, R43)
- Every inbound LinkedIn reply or new message (PK, CPH, CV, invitation replies, anything else) must get a Danish draft in Michael's style from the whole thread, Tips loaded live from Google Drive, and go into the combined approval mail with Ja/Nej/Ret buttons (tools/make_button.py, run_checked_send.sh, no Make). Nothing is sent without Ja; Ret = his corrected text is sent directly after live checks.
- Only exception: Beata Kaminski may be answered directly, short and friendly, never a meeting or time.
- Guard: `python3 -I tools/reply_guard.py scan <threads.json>` must exit 0 before a run ends (gap = draft and mail now); `reply_guard.py send-check <id>` before every send. Spec and proposed schedule: setup/reply_handling_job.md. Routine schedules change only with Michael's OK.
