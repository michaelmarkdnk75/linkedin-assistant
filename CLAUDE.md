# LinkedIn assistant

Rules: /mnt/project-files/linkedin-stats/plans/outreach_rules.md.

## Watchdog
Use the `vagthund` subagent (.claude/agents/vagthund.md) at the start and end of every LinkedIn session and whenever a scheduled task fails, is missed, uses stale data, or approval pickup looks wrong. It self-heals, logs fixes in linkedin-stats/logs, and only mails Michael when he must act.

## Approval flow and quota proposals (Michael 28/11-2026, rules §69-§71 in outreach_rules.md)
- RET = approval with corrections, never a rejection: fix the text, register it as a new proposal id, mail it as a new Ja/Nej/Ret the same day, send only on the new Ja. A Ja that is held (wrong person, 2nd degree, no credit) gets a new Ja/Nej/Ret mail the same day. Guard: `python3 -I /mnt/project-files/linkedin-stats/tools/ret_guard.py`.
- Every morning proposals for invites, messages and InMails must be at least 1.5 x the unused quota (InMails limited by credits); new round in the afternoon if too few approved. Guard: `tools/proposal_coverage.py <live limits.json> --mode morning|afternoon --credits N`. Supersedes §67b invite ceiling.
- Status mails start with "Venter på dit svar (N)" and carry the Ja/Nej/Ret buttons (guard: tools/status_mail_check.py, wired into run_checked_send.sh).
- Register R35-R38 and tests: setup/regressions.md, `sh /mnt/project-files/linkedin-stats/tests/run_regressions.sh` must stay green.
