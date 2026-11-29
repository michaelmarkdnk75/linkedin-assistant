# LinkedIn assistant

Rules: /mnt/project-files/linkedin-stats/plans/outreach_rules.md.

## Watchdog
Use the `vagthund` subagent (.claude/agents/vagthund.md) at the start and end of every LinkedIn session and whenever a scheduled task fails, is missed, uses stale data, or approval pickup looks wrong. It self-heals, logs fixes in linkedin-stats/logs, and only mails Michael when he must act.

## Sent check
Before saying anything is unsent, pending or not contacted (or drafting to a person), search live Gmail `in:sent newer_than:7d` and run `tools/sent_guard.py check` (outreach_rules.md §78, R46). Michael sends mails himself; his Sent folder is the truth.
