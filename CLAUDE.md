# LinkedIn assistant

Rules: /mnt/project-files/linkedin-stats/plans/outreach_rules.md.

## Watchdog
Use the `vagthund` subagent (.claude/agents/vagthund.md) at the start and end of every LinkedIn session and whenever a scheduled task fails, is missed, uses stale data, or approval pickup looks wrong. It self-heals, logs fixes in linkedin-stats/logs, and only mails Michael when he must act.

## Approval flow and quota proposals (Michael 28/11-2026, rules §69-§71 in outreach_rules.md)
- RET = Michael's approval (§75, 29/11 00:29, replaces the old re-mail rule): when he presses Ret and sends his edit ("LI RET <id>" in Gmail, incl. sent/trash), send his text UNCHANGED directly on LinkedIn after live check (1st degree, no dialogue 14 days), no new Ja/Nej/Ret mail; failed check = cancel with note "HOLD <reason>" and tell him. Every mail-sending job also needs a poll for klik sheet + Gmail "LI RET" (§74), guard `tools/answer_guard.py`. A Ja that is held (wrong person, 2nd degree, no credit) gets a new Ja/Nej/Ret mail the same day. Guard: `python3 -I /mnt/project-files/linkedin-stats/tools/ret_guard.py`.
- Every morning proposals for invites, messages and InMails must be at least 1.5 x the unused quota (InMails limited by credits); new round in the afternoon if too few approved. Guard: `tools/proposal_coverage.py <live limits.json> --mode morning|afternoon --credits N`. Supersedes §67b invite ceiling.
- ONE APPROVAL MAIL PER DAY (Michael 29/11 13:12Z, rules §77, R45): "LI SAMLET: alt der venter paa dit svar <dd/mm>" holds everything that waits, the dagsplan is a SECTION of it (never its own mail). Headings + bullets, NO <table>, FULL text, Ja/Nej/Ret per item (outlined <a> via make_button.py), no item whose person/id already answered (klik sheet fetched live as KLIK_JSON, registry sent/approved/rejected/cancelled, LI RET mails). Later mails same day only with ids not mailed today. Guard `tools/approval_mail_guard.py` runs inside run_checked_send.sh (exit 6, needs `KLIK_JSON=<live klik fetch>`), ledger drafts/approval_mail_ledger.json.
- Status mails start with "Venter på dit svar (N)" and carry the Ja/Nej/Ret buttons (guard: tools/status_mail_check.py, wired into run_checked_send.sh).
- Register R35-R38 and tests: setup/regressions.md, `sh /mnt/project-files/linkedin-stats/tests/run_regressions.sh` must stay green.
