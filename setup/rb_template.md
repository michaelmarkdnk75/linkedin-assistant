# Template RB (open job search, 1st-degree C-level/IT messages), Michael 02/12-2026

Mirror of the live files in /mnt/project-files/linkedin-stats (plans/outreach_rules.md §80, plans/message_templates.md section RB, setup/regressions.md R48). Naming: Michael's "skabelon R" = RB, because section R is already the invitation note (§72, invite_note_guard).

## 80. SKABELON RB: ÅBEN JOBSØGNING I BESKEDER TIL 1. GRADS C-LEVEL/IT-KONTAKTER (Michael 02/12-2026 14:40 DK, "Dine besked-skabeloner rammer ikke. Jeg skal være åben om, at jeg søger en ny rolle.") - PERMANENT, every routine/prompt that drafts a message to a 1st-degree C-level/IT contact without a dated company signal (PK-, parkeret-, track D3/F-rækker). Guard tools/rb_guard.py, test RBGuard, R48.
- 80a Navn: Michael kalder den "skabelon R". Sektion R i message_templates.md er allerede INVITATIONSNOTEN (§72), så beskedskabelonen hedder RB (R-BESKED) i filer, regler, drafts og guard. R = invitationsnote (uændret), RB = besked. Sagde Michael "skabelon R" om en besked til en 1. grads kontakt, betyder det RB.
- 80b Årsag: PK29-6..13 (28/11) blev skrevet efter §72b "ingen jobsøgning i første kontakt", som gælder invitationsnoter, men blev brugt på beskeder. Teksterne endte med "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten" og løse fagspørgsmål (NIS2, trusselsbilledet, governance) og skjulte ærindet. §72b er nu begrænset til invitationsnoter.
- 80c Regel: RB-tekst = "Hej <fornavn>" + "Vi har været forbundet siden <år>[, uden at jeg har skrevet før]." + én kort, faktuel, live-tjekket observation + den faste jobsætning ("Jeg leder lige nu efter en ny rolle som head of eller direktør i IT, hvor IT er til for forretningen, med erfaring fra 75+ medarbejdere globalt. Hvis du ser roller eller kender en, jeg bør tale med, hører jeg meget gerne fra dig.") + "Mange hilsner / Michael". Åben om jobsøgningen, aldrig "fritstillet" først, ærindet gemmes ikke bag et fagspørgsmål. Ingen fast mødetid, ingen CV-anmodning, ingen emojis, ikke "Kære", ikke "Med venlig hilsen". Opfind intet, [TJEK] ved tvivl. Live dialogtjek før afsendelse (§6, 14 dage).
- 80d Retiret: den gamle afslutning "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten", "Det er et emne, jeg selv arbejder med" og løse fagspørgsmål (NIS2, trusselsbilledet, cyberresiliens, "Hvad fylder mest ...") afvises i ALLE forslagsbokse i godkendelsesmails, og i RB-udkast. Spørgsmålstegn er ikke tilladt i RB.
- 80e Guard: `python3 -I tools/rb_guard.py check drafts/rb_<dato>.json` (exit 0 før mail), `mail` kører i run_checked_send.sh for ALLE godkendelsesmails (exit 8), `send-check <json> <id>` lige før send_linkedin_message. Michaels egen RET-tekst (source "ret") er undtaget (§75). Test: tests/test_regressions.py RBGuard, statisk scan af prompts/skabeloner, R48.
- 80f 02/12: PK29-9..13 annulleret (registry cancelled, "-> PK29-<n>r"), erstattet af PK29-9r..13r med Michaels tekster (drafts/rb_2026-12-02.json). Ja eller Ret på et gammelt id sender den NYE tekst (svar på annulleret id mapper til efterfølgeren). V29-1 (Marco Axkær) var allerede sendt 29/11 17:35Z (live set 02/12) og er ikke ventende.

---

## RB. ÅBEN JOBSØGNING TIL 1. GRADS C-LEVEL/IT-KONTAKTER UDEN DATERET SIGNAL - Michael 02/12-2026 14:40 (§80). (Michael kalder den "skabelon R"; sektion R ovenfor er invitationsnoten, derfor RB.)
Hej {fornavn}
Vi har været forbundet siden {år}[, uden at jeg har skrevet før]. {Én kort, faktuel observation om rolle/virksomhed, kun live-tjekket.} Jeg leder lige nu efter en ny rolle som head of eller direktør i IT, hvor IT er til for forretningen, med erfaring fra 75+ medarbejdere globalt. Hvis du ser roller eller kender en, jeg bør tale med, hører jeg meget gerne fra dig.
Mange hilsner
Michael
Regler: kort, varm, personlig, ikke tiggende. Åben om jobsøgningen; led aldrig med at være fritstillet; skjul ikke ærindet bag et fagspørgsmål. Ingen fast mødetid, ingen CV-anmodning, ingen emojis, ikke "Kære", ikke "Med venlig hilsen". Opfind intet; [TJEK] ved tvivl. Live dialogtjek før afsendelse. FORBUDT (guard tools/rb_guard.py): "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten", "Det er et emne, jeg selv arbejder med", løse fagspørgsmål (NIS2, trusselsbilledet, governance, cyberresiliens) og spørgsmålstegn. Eksempler: PK29-9r..PK29-13r i drafts/rb_2026-12-02.json (Michaels egne tekster).


---

R48 (02/12, §80): messages to 1st-degree C-level/IT contacts (PK29-9..13) hid the job search behind topic questions (NIS2, trusselsbillede) and ended "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten". Guard tools/rb_guard.py (run_checked_send.sh exit 8, send-check before send, check before mail), rule §80, test RBGuard.

Wiring (live files, not in this repo): tools/run_checked_send.sh runs `rb_guard.py mail "$H" "$@"` for every approval mail (exit 8); run `rb_guard.py send-check drafts/rb_<date>.json <id>` right before send_linkedin_message.
