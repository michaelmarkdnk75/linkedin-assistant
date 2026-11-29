# Svar-vagt: automatisk håndtering af modtageres svar (Michael 29/11-2026, outreach_rules.md §76)
STATUS: første kørsel udført manuelt 29/11 (Klaus Wind, Asger Jacobsen, Morten Reipuert Christiansen). Job IKKE oprettet; tidsplan foreslået, venter på Michaels OK (ingen eksisterende routine-tid ændres). Eksisterende "LinkedIn DM check" (trig_01T2ZXZ1FpnL372WUhU7tnqV, 08:05/11:05/14:05/17:05/20:05 DK) er ejer af DM-svar; dette udvider den, opretter ikke en dublet (§51b).

## Fund 29/11
1. DM-checkets 3-timers hul: Klaus' svar kl. 11:37 DK blev ikke set før næste kørsel 14:05.
2. DM-checkets mail ("[LinkedIn] Nye beskeder med svarudkast") brugte "Send forslag"-knapper og et Ret-link uden "mailto:" (virker ikke), ikke Ja/Nej/Ret. Asger og Morten lå derfor ubesvaret fra 11:09 DK.
3. Intet job tjekkede, at hver indgående tråd havde et forslag.

## Foreslået tidsplan (afventer OK)
A) Behold DM check som den er (5 kørsler). B) Ændr DM-checkets mailtrin 3 til Ja/Nej/Ret via tools/make_button.py (+ run_checked_send.sh) og tilføj trin 1b "LI RET <id>" i Gmail (inbox + label LI-godkendelser) som direkte send (§75). C) Nyt let job "LinkedIn svar-vagt" hver time kl. 07:35-21:35 DK: ét kald get_my_latest_linkedin_conversations (page_size 40); kun hvis en tråd har unread_count>0 eller aktivitet efter sidste kørsel: fuld kørsel nedenfor, ellers ingen tråd, ingen mail. Hul i hhver time = max ca. 1 time.

## Kørsel (prompt-udkast til svar-vagt)
1. Tools i ét ToolSearch. Læs §42, §51, §57, §72b, §75, §76 og plans/message_templates.md sektion S + Q.
2. TIPS: list Drive-mappen 14lpPF4uM_Oe_IZi57vXjSuHwzVamBK2Y live, læs filer om outreach/hiring manager, kør tools/tips_stamp.py "Google Drive" <id>=<titel>. Drive nede = ingen forslag, meld fejl til Michael.
3. SEND godkendt (først): Sheet klik!A:I (klik_pickup.py, første klik vinder) + Gmail inbox og label LI-godkendelser "LI JA|NEJ|RET <id>" (RET = hans tekst er godkendt og sendes uændret). Før hvert send: reply_guard.py send-check <id> (exit 0), live tjek af tråden (ingen besked fra Michael efter hendes/hans seneste, §42), check_linkedin_message_sent, preview -> commit_token, verificér live, proposal_registry.py set <id> sent, trash håndterede godkendelsesmails.
4. FIND: get_my_latest_linkedin_conversations page_size 40; for tråde med unread_count>0 eller aktivitet siden sidste kørsel: get_my_latest_linkedin_messages (parameter linkedin_conversation_sid) og læs hele tråden. Byg threads.json (sid, name, last_dir, last_at, closer).
5. DRAFT pr. tråd uden forslag: Michaels stil (my-writing-style), skabelon S, contact_lookup.py, kalender (møde = 3 ledige tider + HOLD), brand-review, proposal_registry.py check/add (channel message, target = conversation sid, id = beskedens sid). Beata Kaminski: svar direkte (send-check), kort og venligt, aldrig møde.
6. MAIL: én samlet mail "LinkedIn: svar på <n> beskeder <dd/mm>" via tools/make_button.py, run_checked_send.sh (exit 0), Gmail send_message htmlBody. Øverst "Venter på dit svar (N)". Påmindelse én gang for forslag > 3 t.
7. GUARD: `python3 -I tools/reply_guard.py scan threads.json` (exit 0 kræves). Exit 1 = lav forslag nu. Log en linje i logs/reply_guard_<dato>.md. Opdater /mnt/project-files/linkedin-dm/state.json (li_drafts, handled_message_ids).
8. SIDSTE TRIN: set_thread_resolved true (intet venter på Michael i tråden; mailen er overleveringen).
