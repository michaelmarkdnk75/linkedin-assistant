# LinkedIn assistant

Rules: /mnt/project-files/linkedin-stats/plans/outreach_rules.md.

## Watchdog
Use the `vagthund` subagent (.claude/agents/vagthund.md) at the start and end of every LinkedIn session and whenever a scheduled task fails, is missed, uses stale data, or approval pickup looks wrong. It self-heals, logs fixes in linkedin-stats/logs, and only mails Michael when he must act.

## Replies from recipients (locked 29/11-2026, outreach_rules.md §76, R43)
- Every inbound LinkedIn reply or new message (PK, CPH, CV, invitation replies, anything else) must get a Danish draft in Michael's style from the whole thread, Tips loaded live from Google Drive, and go into the combined approval mail with Ja/Nej/Ret buttons (tools/make_button.py, run_checked_send.sh, no Make). Nothing is sent without Ja; Ret = his corrected text is sent directly after live checks.
- Only exception: Beata Kaminski may be answered directly, short and friendly, never a meeting or time.
- Guard: `python3 -I tools/reply_guard.py scan <threads.json>` must exit 0 before a run ends (gap = draft and mail now); `reply_guard.py send-check <id>` before every send. Spec and proposed schedule: setup/reply_handling_job.md. Routine schedules change only with Michael's OK.

## Messages to 1st-degree contacts: template RB (locked 02/12-2026, outreach_rules.md §80, R48-R50)
- Long-standing 1st-degree C-level/IT contacts (PK rows) get the C-LEVEL FORM: "Vi har været forbundet siden <år>" + one factual observation + "Jeg leder efter en ny rolle som IT-chef, Head of IT eller IT-direktør." + exactly ONE verbatim RESULT line (c, e) from plans/evidence_bank.md + "Kender du en i dit netværk som jeg måske bør tale med, eller ser du måske en mulighed hos jer?" No small talk ("Hvordan går det"), exactly one question (the closing ask), no welcome wording, no head-of/75+ text (setup/rb_template.md). Only NEW inviters get the section Q welcome. Michael's "skabelon R" = RB; section R stays the invitation note.
- Retired: "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten", loose topic questions. Guard `python3 -I tools/rb_guard.py check|send-check|mail` (run_checked_send.sh exit 8) must pass before mail and before every send.
