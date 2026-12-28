# Õppetunnid

## Markdown-list vajab tühja rida ette
- Python-Markdown (vaade) ei alusta listi lõigu sees. "Voo järjekord:" ja "1. ..." ilma tühja reata renderdub ühe pika lõiguna.
- Reegel: lõigu või sildi järel tühi rida enne iga listi (`1.`, `-`). Pealkirja järel ei pea.
- Kontroll: pärast `tools/md_vaade.py` käivitust otsi genereeritud HTML-ist `<ol>` või `<ul>` kohta.

## Skilli otsus peab olema seotud tegevusega
- Ticket-plan sammus 9 kirjutati "reviewer otsus", aga CHANGES REQUESTED järel ei olnud reegli, mis tagasi arendusse viib. Lisatud ülevaate ring (max 2 parandusringi).
- Lehe ja skilli vastuolu kontrolli: lehe jaotis 9 väitis "skill ei käivita agente", skill käivitab reviewerit.

## Tugevam mudel viimasesse parandusse, mitte reviewerisse
- Kui parandusringe on piiratud, kasuta tugevamat mudelit viimase ringi arenduseks (parandus), mitte reviewerile. Reviewer jääb tavamudeliks.
- Kutse: alamagent `implementer`, mudel ring 1 `haiku`, ring 2 `sonnet`, ring 3 `opus` (Claude). Copilot: sama aste, plaani lubatud mudel.
