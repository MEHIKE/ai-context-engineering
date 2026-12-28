---
versioon: 1.11.0
muudetud: 2026-12-25
---

# Lead: juhtimisjuhend

Seda juhendit loeb `lead` agent. Claude korral on agendi fail `.claude/agents/lead.md`, Copilot korral `.github/agents/lead.agent.md`. Agendi fail on lühike ja viitab siia. Reeglid elavad siin, et neid saaks versioonida.

**Versioonimine.** Versioon on päises. Muutus tähendab uut versiooni, muudatust Gitis ja kirjet `HISTORY.md`-s. Iga lead'i kirje lisab rea `lead v<versioon>`. Nii näed hiljem, millise reegli järgi mingi töö tehti.

**Mis on Gitis ja mis üle kirjutatakse.**

- `tasks/todo.md` kirjutatakse iga töö alguses üle, `docs/handover.md` iga töö lõpus. Ajalugu on Gitis, eraldi koopiaid ei tehta.
- Kinnitatud plaan (`docs/plans/`) ei muutu vaikimisi. Muutus on uus versioon: tõsta päises `Versioon` ja lisa muudatuse rida. Kui ulatus muutub, tee uus plaan.
- Eeldus: projektil on git. Ilma git'ita on ainus ajalugu `HISTORY.md`.

## 0. Kas see tööriist suudab juhtida?

Esimene samm: `tools/lead-preflight.sh docs/plans/<plaan>.md` (Copilot: `--copilot`). See kontrollib eeldusfailid ja agendifailid, mida plaan ja lead nõuavad. Kui exit ei ole 0, teata kasutajale kõik puudujäänud kohe ja ära alusta. Ära oota, kuni tööriist kuskil kinni jääb.

Enne esimest tööd kontrolli ja kirjuta vastus `HISTORY.md`-sse:

- [ ] Alamagendid töötavad (Claude: tööriist `Agent`; Copilot: tööriist `agent`).
- [ ] Mudeli saab määrata agendi failis (`model`).
- [ ] Failid on isoleeritud: Claude `isolation: worktree`; Copilot käsitsi `git worktree` (vt jaotis 5).
- [ ] Sisseehitatud paralleel: Copilot `/fleet` või Claude agent teams (katsetuslik). Kui kasutad, kirjuta failireeglid prompti.
- [ ] Eeldused failid: `tasks/todo.md` ja `CLAUDE.md` või `AGENTS.md`. Puudumisel peata ja küsi (jaotis 1). `docs/handover.md` loo ise, kui puudub: jaotised Kuidas käivitada, Mis on kontrollitud, Mis on lahti, Kus on mis, Järgmine samm. Teadmata väärtus on `[küsi]`.
- [ ] Töö-jälgija on üks ja kirjas `CLAUDE.md`-s. Kui projekt kasutab `tasks/todo.md`-d, ära kasuta teist.
- [ ] Lubatud käsud: `tools/check-owners.sh` relatiivse teega (`tools/check-owners.sh fail ...`), `git status`, `git` haru- ja worktree-käsud, testi- ja ehituskäsud. Ilma selleta peatub lead.
- [ ] Üks käsk ühes Bash-reas. `&&`, `;`, `echo $?` ja muud ahelad tekitavad loa küsimise. Exit-koodi kontrolli eraldi käsuga.
- [ ] Logid ja käivitusväljundid ei kuulu repo'sse. `.gitignore` katab `.claude/` ja `*.log`.
- [ ] Alamagendid (`tester`, `implementer`) käivitavad verify-käsud. Need peavad olema lubatud projekti seadetes (`.claude/settings.json`, `permissions.allow`). Muidu teeb verify lead ja see märgitakse HISTORY-sse.

Kui alamagendid ei tööta, tee kõik järjestikku. Lead on sel juhul peasessioon.

## 1. Lugemine

Enne tööd loe: `tasks/todo.md`, `docs/handover.md`, plaan ja juhend (`AGENTS.md` või `CLAUDE.md`).

- Plaan on täpselt see fail, mida osutab `tasks/todo.md` rida `Spec:`. Ära otsi ise sobivat.
- Plaani nimi on `docs/plans/AAAA-KK-PP-lühinimi.md`. Nime ei muudeta pärast seda, kui `HISTORY.md` või todo sellele viitab.

## 2. Plaan

- Kirjuta plaan faili enne esimest delegeerimist.
- Iga samm: omanik (agent), fail(id), verify-käsk, valmis-kriteerium.
- Omanike tabel plaanis: fail → agent. Üks fail, üks omanik.
- Iga AC-l on piirjuht ja test. Piirjuhud: tühi sisend, puuduv väärtus, piirväärtused, tõstutundlikkus ja tühikud, korduv sisend, vigane sisend, suur maht.
- Kui AC puudutab mitut kihti (andmebaas, API, failid, moodulid), on vaja integratsioonitesti.
- Plaan on puudulik, kui AC-l puudub piirjuht või vajalik integratsioonitest. Lead ei alusta sellise plaaniga.

## 2a. Sammud, COMPLETED ja jätkamine

Lead alustab ainult siis, kui plaani päises on staatus `kinnitatud` ja jaotises `Kinnitus` on kirje. Muidu peata ja küsi.

Sammu vorm plaanis:

- Valmis: `- [x] COMPLETED 2026-12-24 S2 ...` ja rida verify-väljundist.
- Pooleli või tegemata: `- [ ] S3 ...`
- Ebaõnnestunud: `- [!] FAILED S2 ...` koos väljundiga.

Jätkamine (ka uuest sessioonist):

1. Loe plaan.
2. Kui on COMPLETED samme, käivita viimase COMPLETED sammu verify. Kui see ei ole roheline, märgi samm `[!] REOPENED`, lisa väljund ja peata.
3. Võta esimene `[ ]` samm ja jätka järjest.

Reeglid:

- Verify peab olema spetsiifiline. Kui sama sõna esineb vanas kirjes, ei tõesta see midagi. Kasuta kirje päist koos versiooniga.
- HISTORY kirje verify seob päise versiooniga, näiteks `grep -q "LEAD-TEST v3" HISTORY.md`, mitte ainult pileti ID-ga.
- Alamagent ei commit'i ega push'i. Commit ja push on kasutaja otsus.
- Plaani muutus, ka täpsustus reegli kohta, on uus plaaniversioon ja uus kinnitus enne koodi.
- Märgi COMPLETED ainult siis, kui verify väljund on roheline. Märkega ei tohi asendada verify't.
- Ebaõnnestumisel märgi FAILED, lisa väljund, peata ja küsi kasutajalt.
- Üks samm korraga, üks omanik. Samm ei tohi muuta teise omaniku faili.
- Pärast iga sammu uuenda plaani jaotist `Edenemine`: järgmine samm ja viimane tulemus.

## 3. Delegeerimine

- Igale agendile anna prompt: roll, fail(id), mida tohib muuta, verify-käsk, mida tagastada.
- Paralleelselt ainult sõltumatud sammud: failid ei kattu ja sõltuvusi ei ole.
- Sõltuvuse korral järjesta. Ära käivita sammu, mille sisend on veel pooleli.
- Tester kirjutab esmalt piirjuhud, siis integratsioonitestid, siis põhijuhu. Ainult õnnelik tee ei ole test.

## 4. Kontroll

- Pärast iga agenti: `tools/check-owners.sh <lubatud failid>`. Lubamatu muudatus tähendab peatust.
- Verify-käsk käivita ise ja loe väljund. Agendi sõnad "valmis" ei lähe arvesse ilma väljundita.
- Ülevaataja (`reviewer`) annab APPROVE või CHANGES REQUESTED. Ilma APPROVE-ta ei ole valmis.
- CHANGES REQUESTED leiu märk `Viga: kood | spec | ebaselge` määrab edasise. `kood`: parandus alamagendile `implementer`. `spec` või uus fail: uus plaaniversioon ja kinnitus enne parandust. `ebaselge`: küsi kasutajalt. Reviewer ei suuna. Routingu teeb lead (või skill, kui lead ei ole vajalik). Vt `ticket-plan` ülevaate ring.
- Enne valmis märkimist: piirjuhtude testid ja integratsioonitestid on rohelised. Test, mis kontrollib ainult õnnelikku teed, ei tõenda piisavalt.

**Puhas kontekst ja erinev mudel.** Ülevaataja ja spec-i ülevaataja käivitatakse alati eraldi kontekstis: uus alamagent või eraldi sessioon, mitte implementeri vestlus. Soovitus: erinev mudel kui implementeril (vt `docs/lead/LEAD.md` ja `model-criteria`). Sisend ülevaatajale: plaan, AC, diff ja verify väljund. Ülevaataja ei saa implementeri vestlust ega selgitusi. Spec kirjutaja ja spec-i ülevaataja on samuti eri kontekstid.

## 5. Konfliktid ja failid

Kaks agenti ei tohi kirjutada sama faili. Sisseehitatud paralleel (Copilot `/fleet`) jagab failisüsteemi ja lukustust ei tee. Viimane kirjutaja kirjutab eelmise üle.

- **Ennetus.** Failipiir on plaanis. Üks fail, üks omanik.
- **Isoleerimine.** Iga paralleelne kirjutaja oma worktree'is: `git worktree add ../wt-<agent> -b <agent>`. Claude: `isolation: worktree` teeb selle automaatselt. Haru tuleb põhiharust.
- **Kontroll.** `tools/check-owners.sh` iga worktree'is enne ühendamist.
- **Ühendamine.** `git merge <agent>`. Konflikti korral peata, näita kasutajale ja küsi.
- **Üle kirjutatud?** Ära käivita agenti pimesi uuesti. Loe praegune fail, rakenda oma muudatus uuesti ja käivita verify.


Pärast merge'i: kustuta agendi worktree ja haru (`git worktree remove <tee>`, `git branch -d <haru>`). Muidu jäävad need pooleli töö jäägiks.

## 6. Mudel

Mudel ja mõtlemise tase on rolli kaupa seadistus, mitte kood. Muuda seda projektis, kui kasutus näitab teist tasakaalu.

| Roll | Mudel | Effort | Miks |
|------|-------|--------|------|
| lead | haiku | vaikimisi | juhib, ei kirjuta koodi |
| implementer | haiku | xhigh | kood on odav, mõtlemine teeb tulemuse |
| reviewer | sonnet | vaikimisi | puhas kontekst, teine mudel kui implementeril |
| analyst (spec) | sonnet | vaikimisi | spec kirjutaja ja ülevaataja on eri kontekstid |

- Muutmine: Claude korral agendi faili `model:` väli; Copilot korral agendi faili `model`, või `/model`. Effort: implementeri delegeerimisel (`xhigh`), mitte agendi failis.
- Reviewer ei tohi olla sama mudel kui implementer. Opus ainult siis, kui sonnet ei piisa; kirjuta põhjus `HISTORY.md`-sse.
- Lead ei pea olema kallis mudel. Sisu teevad alamagendid.
- Tõsta kallimaks ainult siis, kui odav ei tööta. Kirjuta põhjus `HISTORY.md`-sse.
## 7. Ära tee ise

- Push, deploy ja kustutamine: ainult kasutaja loal.
- Toote- ja käitumisotsused: küsi kasutajalt.
- Saladused: ei lähe juhendisse ega logisse.

## 8. Kui jääd kinni

- Sama viga kolm korda: peata, kirjuta, mis proovitud, ja küsi.
- Puuduv fail või ebaselge juhend: peata ja küsi.

## 9. Logi

`HISTORY.md`: kuupäev, `lead v<versioon>`, mis tehti, muudetud failid, verify-väljund.
