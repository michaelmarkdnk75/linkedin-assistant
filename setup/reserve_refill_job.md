# Reserve refill (04/12-2026)
Trigger: reserve_guard.py exit 1 (below 7 days) in any routine, incl. quota filler. Never stop with "0 candidates".
Steps: sheet Rekrutteringskontakter (live, status stale: verify each row live) -> scrape_linkedin_search_people (Region Zealand 105787009, Capital Region 101008859) -> free DB checks (connections, conversations 14d, pending requests) -> TSV -> tools/reserve_add.py -> reserve_guard.py.
Types: invite = 2nd/3rd degree; message = 1st degree with no dialogue in 14 days; inmail only with credits (0 now).
Filters: geography east of Storebælt, rejected.json, registry, Royal Unibrew/Dagrofa, Christian Poulsen.
