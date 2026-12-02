# Template RB (section Q text for 1st-degree messages), Michael 02/12-2026

Mirror of the live files in /mnt/project-files/linkedin-stats (plans/outreach_rules.md §80, plans/message_templates.md section RB, setup/regressions.md R48). Michael's "skabelon R" = RB, because section R is already the invitation note (§72). rb_guard.py needs tools/welcome_guard.py (PR 12) next to it and fails closed if it is missing.

## 80. SKABELON RB = SEKTION Q TIL ALLE BESKEDER TIL 1. GRADS KONTAKTER (Michael 02/12-2026 14:40 + RETTELSE 14:51 DK) - PERMANENT, every routine/prompt that drafts a message to a 1st-degree contact without a dated company signal (PK-, parkeret-, track D3/F-rækker, headhuntere, HR, C-level, IT-ledere). Guard tools/rb_guard.py, test RBGuard, R48.
- 80a Navn: Michael kalder den "skabelon R". Sektion R i message_templates.md er INVITATIONSNOTEN (§72), så beskedskabelonen hedder RB i filer, regler, drafts og guard. R = invitationsnote (uændret), RB = besked.
- 80b Rettelse 14:51 DK (erstatter min første RB med head-of-teksten): ALLE får den bløde sektion Q-tekst, også headhuntere, HR, C-level og IT-ledere: tak/konkret detalje + "Hvad fik dig til at connecte?" + åben om at han finder sin næste rolle som IT-chef. Head-of-teksten ("leder lige nu efter en ny rolle som head af eller direktør i IT ... 75+ ... Hvis du ser roller eller kender en") bruges ikke længere i beskeder. Dette indsnævrer §58/skabelon H for beskeder; invitationsnoter følger stadig §72. Åbenheden om jobsøgningen ligger i Q-sætningen "Jeg er selv i gang med at finde min næste rolle som IT-chef".
- 80c Årsag: PK29-6..13 (28/11) blev skrevet efter §72b "ingen jobsøgning i første kontakt", som kun gælder invitationsnoter, men blev brugt på beskeder, og endte med "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten" og løse fagspørgsmål (NIS2, trusselsbilledet). §72b er begrænset til invitationsnoter.
- 80d Retiret og afvist af tools/rb_guard.py: "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten", "Det er et emne, jeg selv arbejder med", løse fagspørgsmål (NIS2, trusselsbilledet, cyberresiliens, "Hvad fylder mest"), head-of-sætningen, CV/mødetid/fritstillet. Den gamle slutning afvises i ALLE forslagsbokse i godkendelsesmails.
- 80e Guard: rb_guard.py kalder welcome_guard.check_text (group standard), så en RB-tekst består welcome_guard. `check drafts/rb_<dato>.json` før mail, `mail` i run_checked_send.sh (exit 8), `send-check <json> <id>` lige før send_linkedin_message. Michaels egen RET-tekst (source "ret") er undtaget (§75). Drafts har felterne concrete (skal stå i teksten) eller concrete_unverified. Konkret led kun fra live/verificeret headline.
- 80f 02/12: PK29-9..13 annulleret; PK29-9r..13r (head-of, mailet 14:50 DK) annulleret igen 14:51 efter rettelsen; gældende er PK29-9q..13q (drafts/rb_2026-12-02.json). Ja eller Ret på gammelt id (PK29-9..13, 9r..13r) sender den gældende q-tekst. V29-1 Marco Axkær var allerede sendt 29/11 17:35Z (live set 02/12) og er ikke ventende.
- 80g Åbent for velkomst-tråden (ejer §79/welcome_guard): §79's undtagelse "group hh beholder head-of-tekst" modsiger Michaels rettelse 14:51 og bør fjernes derfra.

---

## RB. SEKTION Q-TEKST TIL 1. GRADS KONTAKTER UDEN DATERET SIGNAL (PK-beskeder) - Michael 02/12-2026 14:40, rettet 14:51 (§80). (Michael kalder den "skabelon R"; sektion R ovenfor er invitationsnoten, derfor RB.)
Alle (også headhuntere, HR, C-level, IT-ledere) får sektion Q's bløde tekst. Head-of-teksten bruges ikke længere i beskeder.
RB (DA): Hej {fornavn}
Tak for invitationen, godt at være forbundet 🙂 {Jeg kan se, du ...: ét konkret led fra verificeret headline, spændende område.} Hvad fik dig til at connecte? Jeg er selv i gang med at finde min næste rolle som IT-chef, så hvis du støder på noget relevant, hører jeg gerne fra dig.
Mange hilsner
Michael
Regler: som sektion Q (tak, konkret led, blødt spørgsmål, åben om at han finder sin næste rolle som IT-chef). Engelsk version i sektion Q til ikke-danske. Ingen fast mødetid, ingen CV, ikke "Kære", ikke "Med venlig hilsen". Opfind intet; [TJEK] ved tvivl. Live dialogtjek før afsendelse. FORBUDT (guard tools/rb_guard.py): "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten", "Det er et emne, jeg selv arbejder med", løse fagspørgsmål (NIS2, trusselsbilledet, cyberresiliens), head-of-sætningen. Eksempler: PK29-9q..PK29-13q i drafts/rb_2026-12-02.json.
Bemærk: "Tak for invitationen" passer kun hvis personen selv inviterede; ved gamle forbindelser flagges det i forslaget, og Michael kan rette med Ret.

---

R48 (02/12, §80): messages to 1st-degree contacts (PK29-6..13) hid the job search behind topic questions (NIS2, trusselsbillede) and ended "Jeg arbejder selv med IT-drift og -ledelse og vil gerne holde kontakten". Michael 02/12 14:51: everyone gets the soft section Q text, head-of text retired. Guard tools/rb_guard.py (calls welcome_guard.check_text; run_checked_send.sh exit 8, send-check before send, check before mail), rule §80, test RBGuard.
