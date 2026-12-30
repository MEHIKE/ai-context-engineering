## Partii 46: post-quantum skill ja referents (2026-12-30)

Kasutaja valik: uus read-only skill `java-pqc` ja referents. Java-faktid katsetatud (ML-KEM, ML-DSA, SLH-DSA, TLS vaikimisi grupid, KDF, suurused) JDK 21, 25 ja 26 peal. Artikli poliitika ja protsendid jäävad referentsi kinnitamata märgiga.

- [x] 1. Skill `java-pqc` (Claude ja Copilot, identsed, versioon 1.1). Verify: diff identne, alla 500 rea.
- [x] 2. Referents `reference/java-pqc.html` (versioon 1). Verify: `check_course` PROBLEMS 0, lingid lahenevad.
- [x] 3. Security agent (Claude 1.2, Copilot 1.2): samm 4 PQ kontrolliks. Verify: test scratch-projektis, failid muutmata.
- [x] 4. HISTORY, NOTES punkt 13, vaated. Verify: check_course PROBLEMS 0.

## Partii 44: Java 25 versioon ja erinevuste otsing (2026-12-29)

Kasutaja otsus (2026-12-29): Java 25 jaoks tuleb luua eraldi versioon, kui 21 ja 25 vahel on palju erinevusi (sõnastus: "kui on erinevusi palju java versioonides ja nende kasutamises"). Erinevused ja kasutusandmed otsida eraldi, mitte eeldada. Mina tõlgendan: uus skill `java25-modernize` (ainult 22 kuni 25 delta, eeldab `java-modernize` 16 kuni 21 reegleid). Keisid ei muudeta; kui kasutaja tahab keisi 25-s, küsin eraldi.

Plaan:
- [x] 1. Otsing: Java 25 vs 21 erinevused (Oracle migrate ja keele muudatuste leheküljed, JEP-id 22 kuni 25), kasutusandmed (uuringud). Verify: iga väide allika ja kuupäevaga.
- [x] 2. Kompilaatori kontroll: `javac` 25 (temurin-25) ja 21 (JBR), `--release` 21 ja 25, `--enable-preview`. Verify: tulemuste tabel, preview vs final.
- [x] 3. Otsus: mis läheb 25-skilli (final, kasutatav) ja mis jääb välja (preview, eemaldatud). Verify: iga reegel kas kontrollitud või allikast.
- [x] 4. `templates/claude/skills/java25-modernize/SKILL.md` ja Copilot peegel. Verify: viitab `java-modernize`-ile, versioon, alla 500 rea.
- [x] 5. Agent `modernizer`: loeb mõlemad skillid failist, valib sihtversiooni järgi (`skills:` eelklaadimine ei töötanud, vt HISTORY). Copilot peegel. Verify: frontmatter ja sisu.
- [x] 6. Proovikäivitus: scratch 25 projekt (pom release 25), Claude ja Copilot. Verify: agent kasutab 25-delta reegleid, faile ei muudeta.
- [x] 7. `md_vaade` (.venv), `check_course` PROBLEMS 0, HISTORY, NOTES punkt 11, RESOURCES jaotis.
- [x] 8. Keised: `cases/0005/java25/` ja `gradle25/` (release 25). Testid JDK 25-ga scratch-koopiates: Maven 3/3, Gradle 3/3. Eemaldatud kopeeritud tühi `target/`. Verify: `check_course` PROBLEMS 0, vaated olemas.
- [x] 9. Õppelisa: `reference/java-moderniseerimine.html` (referents, versioon 1), link lessonis 0006 (versioon 15). Otsus: referents, mitte lesson 0029 (kviiside tasakaal 84 + 3 ei jagu neljaga). Verify: `check_course` PROBLEMS 0, lingid lahenevad.

## Partii 43: Java moderniseerimise agent ja skill (2026-12-29)

Kasutaja soov (2026-12-29): agent või skill, mis käib koodi üle ja soovitab, kuidas ja mida moodsamaks muuta. Näide: Medium-blogi Java 21 mustritest (HabibWahid). Otsus (mina): eraldi read-only agent `modernizer` ja skill `java-modernize`. `reviewer` jääb puutumata (ta on puhas, eraldi roll). Kui kasutaja tahab reviewerisse lülitada, on see hiljem.

Plaan:
- [x] 1. Otsing: JEP 440, 441, 431, 395, 394, Java 25 LTS, OpenRewrite UpgradeToJava21, SonarQube RSPEC 6880, 6878, 6201, PMD/Error Prone (moderniseerimisreegleid ei leitud). Verify: iga väide allikaga RESOURCES.md-s.
- [x] 2. Blogi väited `javac` 21 ja 17 peal (scratchpad, projekti ei puudutatud): default-lõks, guard-järjekord, null, `--release 17`. Verify: 4 testi, kõik kattuvad blogiga.
- [x] 3. RESOURCES.md: uus jaotis "Java moderniseerimine (2026-12-29)" ja rida Gaps-i. Verify: iga allikas kuupäevaga, kontrollimata väited märgitud.
- [x] 4. `templates/claude/agents/modernizer.md`: read-only (Read, Grep, Glob), model sonnet, `skills: java-modernize`. Verify: YAML päis, versioonirida.
- [x] 5. `templates/claude/skills/java-modernize/SKILL.md`: versioon, mustrite tabel, lõksud, protsess. Alla 500 rea. Verify: frontmatter ja versioon.
- [x] 6. Copilot peegel: `templates/github/agents/modernizer.agent.md` (tools `[read, search]`, mudel TÄIDA) ja `templates/github/skills/java-modernize/SKILL.md`. Verify: sama sisu, versioon.
- [x] 7. Proovikäivitus: scratch-projekt, `claude -p --agent modernizer` vanal Java-failil. Verify: leiab instanceof+cast, if-else, getter-klassi; failid ei muutu.
- [x] 8. `python3 tools/check_course.py` PROBLEMS 0; vajadusel `tools/md_vaade.py` uutele mallidele. Verify: väljund.
- [x] 9. HISTORY.md kirje; NOTES.md avatud punkt (lesson 0029 kinnitamata). Verify: kirjed olemas.
- [x] 10. Copilot CLI proovikäivitus (testkoopia, mudelirida välja): esimene katse ebaõnnestus lipu tõttu (`read search` ei tööta), teine õnnestus (`view glob grep skill`). Verify: skill laadus, 5 gruppi, räsid muutmata. Text block lõks lisatud v1.2.

## Partii 42: guide vs sensor, hook-näide, spec lukus (2026-12-27)

Kasutaja valis artiklist: glossary guide/sensor, PreToolUse exit 2 näide, spec külmutamine 0025-sse.

- [x] 1. Böckeleri artikkel elavast allikast (martinfowler.com, 2026-04-02) ja Claude Code hooks (PreToolUse osa) kontrollitud.
- [x] 2. Hooki skript testitud stdin-JSON-iga: .env ja .env.local exit 2, .env.example ja src/app.py exit 0.
- [x] 3. Glossary: guide, sensor, computational ja inferential. Versioon 8.
- [x] 4. 0009: hook-lõik ja skript, allikas, versioon +1.
- [x] 5. 0025: spec lukus pärast kinnitust, versioon +1.
- [x] 6. RESOURCES.md: Harness ja kontroll jaotis.
- [x] 7. HISTORY kirje, check_course PROBLEMS 0.

## Partii 41: Gradle keis 0005 (2026-12-27)

Kasutaja otsus (2026-12-27): lisa Gradle keis (Gradle on levinum kui Maven). Java keisi ei muudeta.

Plaan:
- [x] 1. `cases/0005/gradle/{kontekst,spec,vibe}/`: sama src kui `cases/0005/java/`, uus `settings.gradle.kts` ja `build.gradle.kts` (Java 21, JUnit 5.11.4 nagu pom.xml). Verify: `./gradlew check` annab sama tulemuse kui Java variandil.
- [x] 2. Gradle wrapper (`gradlew`, `gradlew.bat`, `gradle/wrapper/`) genereeritakse tmp-kaustas ja kopeeritakse keisidesse. Verify: `./gradlew check` töötab iga variandi koopial.
- [x] 3. `tools/md_vaade.py`: lisa globid `*.kts`, `*.gradle`, `*.properties`, `gradlew`, `gradlew.bat` ja KEEL vasted. Verify: uued vaated, olemasolevad muutumata.
- [x] 4. Lesson 0005: Gradle lause ja link `build.gradle.kts` vaatele, versioon +1.
- [x] 5. `cases/README.md`: üks rida 0005 kahe build-tööriista kohta.
- [x] 6. HISTORY kirje, NOTES punkt 8 täpsustus, check_course PROBLEMS 0.

## Partii 40: lingid ja koodivaade (2026-12-27)

Kasutaja otsused (2026-12-27): (1) lisa md_vaade.py-sse cases/0005 Java ja TypeScript koodile vaade; (2) lingi lessonite ja referentsite <code>-s failinimed vaatele; (3) NOTES.md, tasks/ jäävad sisemiseks. Ei commit'i (kursus on kodu-repo kaustas `??`, remote puudub).

Plaan:
- [x] 1. `tools/md_vaade.py`: KOODIFAILID laiendada (.java, .ts, pom.xml, .project), KEEL laiendada, `.project` käsitleda nime järgi. Verify: `.venv/bin/python tools/md_vaade.py` annab uued vaated, olemasolevad jäävad samaks (diff).
- [x] 2. Lingid lessonites ja referentsites (112 linki; 5 mainimist jäi lingitamata, NOTES punkt 8): `<code>failinimi</code>` → link vaatele, ainult ühese vastega; kviisinuppe ja `<pre>` plokke ei muuda. Verify: iga link sihib olemasolevat faili; `check_course.py` PROBLEMS 0.
- [x] 3. Muudetud lessonite ja referentsite versioon +1, kuupäev 2026-12-27 (24 lehte).
- [x] 4. Graafi kontroll: vaated ainult registris 168 → 157; sisemised md jäid nagu olid.
- [x] 5. HISTORY.md kirje, sama muster mis varasemad.
- [x] 6. Järelparandused kasutaja küsimuste järgi: 0005 Java lause (mvn, pom.xml), 0027 paevik.py lähim näide, plan.md glossaris ja plan-template'is malli link.

## Partii 39: harjutused päris käivitustega, vibe ainult 0005 (2026-12-25, ümber 2026-12-26)

Kasutaja nõuded (2026-12-25 ja 2026-12-26): harjutus näitab, mis tegelikult juhtub. Iga lessoni harjutuses on kaks varianti, mõlemad lessoni sisuga: Variant 1 kontekstipõhine (kergem ja raskem keis), Variant 2 spec-driven (punane enne, roheline pärast). Vibe coding keis on ainult ühes lessonis: 0005.

Standard:
- Ülesanne ja mis on lõpp (1 lõik).
- Variant 1 kontekstipõhine: päris käivitus (pytest, grep, git, skript), mis näitab, mida kontekst kattis.
- Variant 2 spec-driven: punane ja roheline väljund ning mis lisandus.
- Sinu katse: sammud, oodatud tulemus, levinud viga, kontroll.
- Kui tööriista ei saa siin käivitada (agent, spec-kit, workflow), märgi see ja kirjuta väljund allikate järgi.
- Väljund kopeeritakse alles pärast käivitust case-kaustal (scratchpad), mitte kirjutatakse mälu järgi.

Staatus:
- [x] 0005: ainus lesson vibe keisiga (vibe, kontekst, spec; pytest, topeltkiri, R3 auk)
- [x] 0001-0004, 0006-0028: Variant 1 kontekst, Variant 2 spec, lessoni teemaga; vibe eemaldatud
- [x] 0011, 0019, 0028: vibe-sildid ümber nimetatud (kasitsi, prompt_ebamaarane, otsus_halb)
- [x] 0022, 0024, 0026: väljundid kontrollitud päris käivitusega, tekst parandatud
- [x] check_course PROBLEMS 0; vibe mainitakse ainult 0005 ja 0028 (kolm lähenemist võrdluses)
- [x] case-kaustad kopeeritud kursuse repo kausta `cases/` (ilma `.git` ja cache-failideta), `cases/README.md`
- [x] 0006 (section 5), 0011 (1, 2, 4, quiz 2, allikad) ja 0001 (punkt 1): privaatsed viited asendatud kursuse mallidega
- [x] 0001 punkt 2 (tabel ilma skriptita) ja punkt 4 (asendatud: miks tööriistu piirata, kolm lähenemist)
- [x] privaatsed viited: 0002, 0023, RESOURCES.md, referentsid (glossary, sync-checklist, cross-tool-config-map, permissions, instruction-layers)
- [x] genereeritud näited: `cases/genereeritud/` (README + spec-kit ja harness näited), lingid lessonites 0014, 0021, 0024
- [x] 0023 `src/orders.py` ja `docs/notes.md` puuduvad `cases/0023/repo/` alt ja `calc.py` eemaldatud
- [x] autori sõnastus "meie repo" lessonites 0004, 0009, 0010
## Partii 38: lessonite harjutused konkreetsete näidete peale (2026-12-25)

Eesmärk: iga lessoni harjutus toetub konkreetsele näitele (päris fail, päris käsu väljund või selgelt märgitud sünteetiline näide). Harjutused viitavad näitele ja annavad oodatud tulemuse. Sisu jääb eesti keelde, tehnilised terminid inglise keeles.

Standard iga lessoni harjutusele (kasutaja nõue 2026-12-25: pikk ja põhjalik, mitte lühike):
- Iga harjutus: 2-4 lõiku selgitust, miks see samm on oluline ja mida ta õpetab.
- Näide on konkreetne: failipuu või fail, käsu väljund, tabel. Sünteetiline näide on märgitud.
- Samm-sammuline juhend, oodatud väljund ja levinud viga koos parandusega.
- `Näide`: sisend, mida õpilane näeb (fail, käsk, väljund). Allikas: `templates/` fail, tööriista väljund või märgitud sünteetiline näide.
- `Harjutused`: 2-4 sammu, mis kasutavad näidet. Iga samm: oodatud tulemus.
- `Kontroll`: käsk või vaatamine, mille järgi näha, kas tehti õigesti.
- Ei lisa uusi väljaspool asjakohaseid väiteid. Väited, mis vajavad allikat, jäävad nagu olid.
- Versioon +1 ja kuupäev 2026-12-25 igas muudetud lessonis. Kviisi vastuste tasakaal jääb samaks (`check_course.py`).

Lessonid (staatus):
- [x] 0001 luba frontmatter (pilot: reviewer-agendi failid, grep-tulemus)
- [x] 0002 juhendite kihid
- [x] 0003 konteksti eelarve
- [x] 0004 plaan enne koodi
- [x] 0005 kontrolltsükkel
- [x] 0006 rollid ja load
- [x] 0007 mudeli valik
- [x] 0008 sessiooni hügieen
- [x] 0009 load ja saladused
- [x] 0010 sisend ja õigused
- [x] 0011 ühtlus projektides
- [x] 0012 mõõtmine
- [x] 0013 juhend on hüpotees
- [x] 0014 pikad ülesanded
- [x] 0015 arendusvoog ja sisseviimine
- [x] 0016 lead ja failid
- [x] 0017 kontekst tühi projekt
- [x] 0018 kontekst suur migratsioon
- [x] 0019 spec enne koodi
- [x] 0020 spec kirjutamine
- [x] 0021 spec-kit labor
- [x] 0022 tühi projekt spec-kit'iga
- [x] 0023 spec-kit olemasoleval koodil
- [x] 0024 spec-kit versioonid
- [x] 0025 spec-kit workflow
- [x] 0026 suur migratsioon spec-kit'iga
- [x] 0027 pilet plaaniks
- [x] 0028 võrdlus ja otsus

Kontroll igal partiil: `python3 tools/check_course.py` PROBLEMS 0; md_vaade kui mallid muutuvad.
Commit: ei tehta, kasutaja otsus.

# Todo: spec-driven moodul (2026-12-23)

Eesmärk: SDD samal tasemel kui kontekstipõhine kursus: juhend, õppetunnid, näited, võrdlustabelid, eelised ja puudused.

## Partii 37: reviewer märgib viga, routing reegli järgi (2026-12-25)

Eesmärk: CHANGES REQUESTED järel ei olnud selge, kas viga on koodis või spec-is. Ticket-plan ütles kahes kohas erinevalt, kes parandust teeb. Reviewer ei suuna, routija rakendab reeglit.

- [x] Reviewer (Claude v1.1, Copilot v1.2): iga leiu juures `Viga: kood | spec | ebaselge`
- [x] ticket-plan SKILL.md v23 (mõlemad koopiad identsed): ring routitakse märgi järgi, rida 29 vs 31 vastuolu lahendatud (parandus implementer'ile)
- [x] LEAD.md v1.11.0, sektsioon 4: routingu reegel
- [x] reference/ticket-plan.html v25
- [x] HISTORY.md kirje 25
- [x] md_vaade.py: 56 md-faili. check_course.py: PROBLEMS 0
- [ ] Päris töö katsetus: implementer ja reviewer agendid ei ole siin paigaldatud, seega ei ole CHANGES REQUESTED tee käivitatud, ainult loetud
- [ ] Commit on kasutaja otsus, ei ole tehtud

## Partii 36: faktikontroll ametlike allikate vastu (GitHub Copilot, Claude Code, AGENTS.md) (2026-12-24)

Eesmärk: kontrollida lessonite ja juhendite loogikat ning faktiväiteid praeguste ametlike juhendite vastu, samuti agentide ja mallide frontmatterit.

- [x] Allikad loetud: Copilot custom agents, instructions support, CLI custom agents, skills, allowing tools, best practices, context management, responsible use, choose-a-model, supported models; Claude sub-agents, memory, skills, permissions, settings, best practices; agents.md; spec-kit README, spec-driven.md, quickstart, existing-projects, integrations, customization, evolving-specs, upgrade, complex-features; Osmani, Fowler, Thoughtworks
- [x] Agentide frontmatter (Claude ja GitHub, 11+11): tööriistad ja aliased ok, `isolation` ok (ainult Claude), `model` GitHub-is vigane
- [x] Skillide frontmatter ja asukohad: ok, välja arvatud `ticket-plan` YAML viga
- [x] PARANDATUD: 6 faili YAML-vigane (`description` sisaldab ": "): claude/agents/architect, security; github/agents/architect, security; claude/skills/ticket-plan, github/skills/ticket-plan (description jutumärkidesse)
- [x] PARANDATUD: 11 GitHub agenti `model: [TÄIDA: ...]` (YAML nimekiri) -> `model: "TÄIDA: ..."` (string)
- [x] PARANDATUD tsitaadid: 0001 "If unset, all tools."; 0006 asendatud dokumenteeritud faktiga (vaikemudel); 0009 ja 0010 ilma leidmata tsitaatideta; 0015 ja projekti-struktuur, sisseviimine "Longer files consume more context and reduce adherence."; 0023 "...existing files"
- [x] PARANDATUD spec-driven.html: kaks tsitaati parafraasiks, Fowleri "the human never touches the code" asendatud kolmanda tasemega (spec-as-source)
- [x] EI OLE VIGA: 0007 "Kirjuta /model üks kord..." on viktoriini vale vastusevariant (A), mitte lessoni väide. Õige vastus ja tekst on korrektsed
- [x] PARANDATUD: 0008 Q3 ("Mis on /compact fookuse lisamise eelis?") -> "Mida teeb /compact?" (õige vastus: kokkuvõte säilitab juhised ja plaani); tabel: fookuse argument kontrollida /help-iga; allikamärge täpsustatud
- [x] PARANDATUD: 0016 "väärtus /model abil" -> mudeli nimi, mida plaan lubab (supported models)
- [x] PARANDATUD: 0018 mudelireegel -> lead ja implementer odavad (haiku), reviewer sonnet, nagu mallid
- [ ] Jäi lahtiseks (otsustamata): lead'il on Edit, Write, Bash, kuigi roll on delegeerida (0006 ja LEAD.md "Ära tee ise"); security-agendil Bash ja execute, kontrolli kehast, et ei muuda faile
- [ ] Kontrollimata: 0009 "Path detection..." ja 0010 "assisted" režiimi väide (Copilot kaart loetud, aga see lõik mitte); 0009 "heuristiliselt" (eemaldatud); spec-driven.html "may be discarded or allowed to drift" (arXiv, ei kontrollitud); 0007 "Miljoni tokeni kontekst ... VS Code-is ja CLI-s"; 0001 Copilot alias "Agent" (Task on dokumenteeritud alias)
- [ ] Disain: lead'il on Edit, Write, Bash, kuigi roll on delegeerida (0006 ja LEAD.md "Ära tee ise"); security-agendil Bash ja execute, kontrolli kehast, et ei muuda faile
- [ ] Ebakindel: 0010 "assisted" režiim ja 0007 "Miljoni tokeni kontekst on saadaval ainult VS Code-is ja CLI-s" (lehti ei loetud)
- [x] Kinnitatud ja korrektne: Copilot tööriistade aliased, `tools: []`, custom instructions pinnad (CLI ei ütle järjekorda), CLI deny võidab, `/speckit-*` vorm, `specify init --here --force`, upgrade `--force`, "Do not manually edit...", "Converge is append-only", Claude CLAUDE.md 200 rida, AGENTS.md ainult kui CLAUDE.md puudub, deny-ask-allow, `isolation: worktree` (Claude), Claude "Ask Claude to interview you instead", "Claude stops when the work looks done", "They aren't enforced configuration."
- [ ] Parandused: ainult kinnitatud vead; lahtised küsimused NOTES.md-sse
- [ ] check_course.py, audit, sticky test, versioonid
- [ ] HISTORY.md ja NOTES.md
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 35: uus läbivaatus, kviisi lingid, kordavad kviisid, pealkirjad, mobiili riba (2026-12-24)

Läbivaatuse tulemus: loogika, järjekord, lingid, versioonid, sticky OK. Leitud ja parandatud:

- [x] Kviisi vastusenupud sisaldasid linke (9 kohta, 7 lessonit). Link nupu sees salvestas vastuse. Lingid eemaldatud, tekst jäi. Checker keelab linkide tagasitulemise
- [x] Kordavad kviisid: 0022 Q1 ja Q2 ning 0026 Q1 ja Q3 asendatud spec-kit spetsiifiliste küsimustega (sama õige täht)
- [x] 0007 Q2 sõnastus: "Mis kulub rohkem, kui valid suurema kontekstiakna?"
- [x] 0010 ja 0013 `<title>` ühtlustatud h1-ga
- [x] Mobiili sticky riba 121 px -> 90 px (valik ja "Viited" teisel real, edenemisriba kolmandal)
- [x] 0004 jaotis 2 jääb nii (Claude'i võrdlus, Copilot tuleb samas jaotises)
- [x] Versioonid: iga muudetud lesson +1 (0002, 0003, 0007, 0009, 0010, 0013, 0015, 0016, 0017, 0022, 0026)
- [x] check_course.py: PROBLEMS 0. Lingid 1716, katkised 0, orvud 0. Sticky 220/220. Kriipsud 0
- [x] HISTORY.md: kirje
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 34: kursuse läbivaatus, viiteta mallid, sisu, kviisid, versioonid (2026-12-24)

Otsused kasutajalt: lingid ja mallid, sisu 0017 ja 0001, kviiside vastused, NOTES/todo sünk, versiooninumbrid kõigile (lessonid ja referentsid), 0001/0013 jääb.

- [x] Viiteta mallid (verify-gate.yml, check-owners.sh, lead-preflight.sh): tools/md_vaade.py genereerib koodivaated, vaade-indeksis on kolm uut rida
- [x] Mobiili tabeli sõnade murdmine (style.css: td ja th välja `overflow-wrap: anywhere` reeglist)
- [x] 0017: spec-kit näide välja, üldine lause; näide lisatud 0022 jaotisse 2 (ilma linkita 0025-le)
- [x] 0001: jaotis 1 Copilot ette
- [x] 0003, 0005, 0008: Copilot lisatud enne Claude'i; 0004 jäi (jaotis 2 on Claude võrdlus ja Copilot tuleb samas jaotises)
- [x] Kviisid: 20 õiget vastust ümber, 16 õppetunnis. Tulemus A 20, B 21, C 22, D 21
- [ ] Verify-gate käsu kuju: jäi. Katsete logid ei muutu, 0025 kasutab teed. Otsus NOTES.md-s
- [x] NOTES.md: 28 õppetundi, versioonide seletus, avatud punktid
- [x] tasks/todo.md: avatud punktid (0028 keelekontroll, tsitaadid) NOTES.md-s
- [x] Versioon: 28 lessonit (17 versioon 2, 11 versioon 1), 26 referentsi (23 lisatud või uuendatud, 3 olemas). check_course.py nõuab versioonirida
- [x] check_course.py: PROBLEMS 0. Audit: 1726 linki, 0 katkist, 0 orvu. Sticky 220/220 (110 lehte, 2 laiust). Kriipsud 0
- [x] HISTORY.md: kirje
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 33: sticky päis mobiilil, lingid ja loogika (2026-12-24)

- [x] Sticky päis kontrollitud kõigil 107 lehel (töölaud ja mobiil)
- [x] Valiku ja mobiili murdmise CSS
- [x] Indeksi "Alus" kirjeldus, arendusvoo tasks/todo.md link
- [ ] Otsus: 0001 ja 0013 ümberjärjestus (nõuab nummerdust)
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 32: katsete register, logid kokkuvõteteks, 0011 harjutus (2026-12-24)

- [x] 0010: kohalik märkus eemaldatud
- [x] 0011: harjutus, jaotised 6-9
- [x] 0021, 0025: logid kirjelduseks ja tulemuseks, detailid registris
- [x] katsetused.html: spec-kit, lead (L1-L5), piirjuhud (P1-P4), versioon 2
- [x] viited registrile: lead-juhend, ticket-plan, 0028
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 31: kursuse läbivaatus (linkimine, nummerdus, versioonid) (2026-12-24)

- [x] Failinimed lingitud vaate-lehtedele (77)
- [x] Lead-juhendi mudelitabel vastavaks agendifailidele
- [x] Ülevaataja reegel arendusvoos; viited viimastele muutustele (0003, 0027); preflight (0016)
- [x] Nummerdus 0003, ticket-plan 10a/10b, spec-driven jaotis 14 järjekord
- [x] Versioonimärk 14 mallile ja arendusviisid
- [x] Otsus: 0010 kohalik märkus, 0011 harjutus, 0021/0025 laborilogid, katsete register (tehtud partii 32)
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 30: piirjuhtude loend ja mutatsioonikontroll (2026-12-24)

- [x] Juhend 14: süstemaatiline piirjuhtude loend (parameetrid, väärtused, järjekord ja salvestus)
- [x] Juhend 14: mutatsioonikontroll ja piirang (täielikkust ei tõesta)
- [x] Õppetund 0028: lõik loendist ja mutatsioonikontrollist
- [x] Juhend versioon 5
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 29: piirjuhud ja integratsioonitestid (2026-12-24)

- [x] Plaani mall ja näidisplaanid: jaotis `Piirjuhud ja testid`
- [x] LEAD 1.8.0 (plaan, delegeerimine, kontroll), ticket-plan v7 (Claude ja Copilot), tester-agendid 1.1
- [x] Juhend 14, kontrollnimekiri, õppetund 0028
- [x] check_course PROBLEMS: 0, md_vaade OK, lingikontroll 0 katkist
- [x] Piirjuhtude ja integratsiooni praktiline katse scratch-projektis (tehtud, vt HISTORY)
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 28: lead 1.7.0, agendimallid stack.md-ks (2026-12-24)

- [x] Strip-otsus: jääb strip(), plaan v3 ei muutu
- [x] LEAD 1.7.0: commit teeb lead, HISTORY verify päisega, Bash ahelad
- [x] Agendimallid: kataloogid ja verify-käsud viidatud docs/stack.md Verify jaotisele (claude ja github)
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 27: lead 1.6.0, alamagentide luba, spetsiifiline verify; katsetus 5 (2026-12-24)

- [x] LEAD 1.6.0: settings.json luba alamagentidele, spetsiifiline verify, plaani muutus = uus kinnitus
- [x] Lead guide 11 ja lesson 0028 vastavalt
- [ ] Katsetus 5: plaan v3, tühikute reegel ainult äärmised. Tulemus ootab
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 26: lead'i eelkontroll (2026-12-24)

- [x] tools/lead-preflight.sh: eeldused, agendid plaanist ja reviewer, untracked hoiatus
- [x] Testid: positiivne (exit 0) ja negatiivne (exit 1, puuduvad loetletud)
- [x] LEAD.md 1.5.0, lead-agendid samm 1, juhend 11, README
- [ ] Katsetus 3: lead peatus S2 enne, ootab otsust (vaste ja tõstutundlikkus)
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 25: lead'i eeldused, katsetus 3 (2026-12-24)

- [x] LEAD.md 1.4.1 jaotis 0: eeldusfailid, töö-jälgija, relatiivne owner check, üks käsk korraga, logid väljaspool repo't
- [x] Lead guide jaotis 11 vastavalt
- [ ] Katsetus 3 (scratch trial-lead3): käib taustal, tulemus ootab
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 24: mudelid rollide kaupa, worktree (2026-12-24)

- [x] Implementer haiku + xhigh (delegeerimisel), reviewer sonnet, lead haiku
- [x] LEAD.md 1.4.0 jaotis 6 tabel: muutmise koht projektis
- [x] Worktree kustutamine: lead agendi samm 7 ja LEAD.md jaotis 5
- [x] model-criteria: rollide kaupa
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 23: ülevaataja puhas kontekst, lead'i katsetus (2026-12-24)

- [x] Reegel kõikides kohtades: LEAD 1.3.0/1.3.1, agendid, mallid, skill v6, juhendid, mudeli kriteeriumid, õppetunnid 0005 ja 0028
- [x] Lead'i katsetus: S1-S4 COMPLETED, tests OK, HISTORY kirje
- [x] Katsetuse nõuded: lubatud Bash-käsud, .gitignore, worktree kustutamine (LEAD 0 ja 5, juhend 11)
- [ ] Owner check: ei käivitatud loata; pärast seadistust läbib
- [ ] Otsus: reviewer mudel opus (kallim)
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 22: lead ja plaani sammud (2026-12-24)

- [x] LEAD.md 1.2.0 jaotis 2a: sammude vorm, COMPLETED, jätkamine
- [x] Lead agendid: viide 2a, number korras
- [x] Plaani mall ja näidisplaanid: checkbox-sammud, Edenemine
- [x] Skill v5: 4+ sammu korral lead, jätkamine
- [x] Juhend (kes arendust juhib, jaotis 5) ja lead juhend (jaotis 10), õppetund 0028 lead-haru ja jätkamise harjutus
- [x] check_course 0, linkikontroll, reach
- [ ] Lead ei ole reaalselt käivitatud (kontrollimata, ainult dokumenteeritud)
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 21: Edasi lugemiseks ilma eelmise õppetunnita (2026-12-24)

- [x] 10 õppetundi: eelmise õppetunni link eemaldatud 'Edasi lugemiseks' jaotisest
- [x] check_course: uus kontroll, CLAUDE.md reegel
- [x] check_course 0, linkikontroll, õppetundide ahel

## Partii 20: kinnitus enne arendust, lingid ja suurus (2026-12-24)

- [x] Skill v4: kõik teed peatuvad enne koodi, kinnitus staatuse kaudu, uus plaaniversioon muudatuse korral
- [x] Plaani mall: Tee ja põhjus, Kinnitus. Näidisplaanid peatuse olekus
- [x] Juhend ja õppetund 0028 uue järjekorraga, harjutused A ja B
- [x] Lingid: indeks (kaart, rühm, tekst), nav.js, 0027 next, spec-driven ja arendusviisid, juhend, README
- [x] Suurus: 0028 on 652 sõna (mediaan 692), jaotamist ei vaja
- [x] check_course 0, linkikontroll, reach, brauseri kontroll
- [ ] Päris pileti katse: ootab pileti teksti kasutajalt
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 19: pileti lahendus (kolm teed) ja katsetatud näited (2026-12-24)

- [x] Skill v3: kontekst/bugi teeb lahenduse ja testid, spec-driven peatub enne koodi, vaba sisend
- [x] Plaani mall: jaotis Tulemus. Näited: NAIDE-101 (spec), BUG-7 (bugi, katsetatud)
- [x] Katse sünteetilises projektis (/private/tmp/claude-501/s/942661982744/scratchpad/trial-paevik): punane test, parandus, roheline, ehitus
- [x] Juhend ja õppetund 0028 ümber kirjutatud, harjutused A ja B
- [x] check_course 0, linkikontroll, brauseri kontroll, HISTORY, vaade
- [ ] Otsus kinnitada: kontekst/bugi tee koodib ilma eraldi kinnituseta (staatus mustand)
- [ ] Päris pileti katse: ootab pileti teksti kasutajalt (Jira-ühendust ei kasutata)
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 18: pileti plaan päriselus, versioonid, õppetund 0028 (2026-12-24)

- [x] Skill: versioonireeglid (pilet, plaan, kinnitus), käivitus (Claude ja Copilot), mõlemad koopiad
- [x] Mallid: pileti versioon ja ajalugu, plaani pileti versioon; näidispilet ja näidisplaan (sünteetilised)
- [x] Õppetund 0028 (3 kviisi, harjutus, allikad), 0027 link, index kaart ja rühm 0019-0028, nav.js, NOTES 28
- [x] Juhend: käivitus, versioonid, näide, mallid
- [x] check_course PROBLEMS 0, linkikontroll, reach, brauseri kontroll
- [ ] Päris pileti katse: BLOKEERITUD. Jira-autentimine lükati edasi ("Not now"). Vaja: pileti tekst (kopeeritud) või võti ja luba autentimiseks
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 17: pileti plaanimustand (2026-12-24)

- [x] Otsus: skill + mall + juhend, agent hiljem kui vaja
- [x] templates/docs/tickets/_template.md, claude ja github skill ticket-plan
- [x] reference/ticket-plan.html (nav.js, versioon), index ja arendusviisid lingid, templates/README read
- [ ] Jira-ühendus testimata (eeldab pileti faili või tööriista)
- [x] HISTORY, vaade, check_course, linkcheck, reach
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 16: sticky riba uutel lehtedel (2026-12-24)

- [x] Viga: arendusviisid ja viimased-muutused ilma nav.js-ita
- [x] Parandus: nav.js lisatud, brauseris kontrollitud (sticky, pealkiri, viited)
- [x] check_course.py: nav.js kontroll (enne 2 probleemi, pärast 0)
- [x] CLAUDE.md: reegel HTML lehtede koostisosade kohta
- [x] HISTORY, vaade

## Partii 15: alias-tabel, mallide versioonid, versioonireegel (2026-12-24)

- [x] Copilot aliased kontrollitud GitHubi allikast. Formaat-lehe tabel parandatud, roles-leht viitab sellele
- [x] 10 agendi- ja skillimallil versioonimärge
- [x] CLAUDE.md: versioonireegel
- [x] Kattuvad referentsid kontrollitud: jäävad (eri roll)
- [x] HISTORY, vaade, check_course, linkcheck

## Partii 14: kursuse läbivaatus (2026-12-24)

- [x] Õppetunnid 0001-0027: järjekord, next-lingid, referentsi viide, "Edasi lugemiseks", lede ja callout, linkide numbrid
- [x] Indeks: lessonite kaardid järjekorras, rühmapealkiri 0014-0018 selgemaks
- [x] Referentsid: kuupäev igal lehel (agentide-komplektid lisatud)
- [x] Mallid: versioon või "Viimati uuendatud" dokumendimallidel. Agendid ja skillid ilma versiooniväljata, otsus ootel
- [x] Kattuvad referentsid: jäävad alles (eri roll), ainus duplikaat (alias-tabel) ühendatud
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 13: arendusviisid kursuse algusesse (2026-12-24)

- [x] Kontroll: algus (0001-0003) ei võrrelnud arendusviise. Võrdlus oli 0027 ja spec-driven juhendis
- [x] reference/arendusviisid.html: plussid ja miinused, millal mida, kombineerimine, prompt-põhine (vibe coding)
- [x] index.html jaotis 1 "Vali viis" ja spec-driven viide
- [x] HISTORY, vaade, check_course, linkcheck
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 12: viimased tööriistade muutused ja pealkiri (2026-12-24)

- [x] Kinnitatud punktid kontrollitud algallikast (6 URL-i, loetud agendi kaudu)
- [x] reference/viimased-muutused.html loodud, index.html ja RESOURCES.md lingitud, NOTES 24 referentsi
- [x] Eelmise vastuse /code-review link parandatud (nädal 30)
- [x] Kursuse pealkiri muudetud: "Agentidega arendamine: kontekst, spec ja kontroll" (index.html, CLAUDE.md)
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 11: SDD juhend Fowleri ja GitHubi allikate järgi (2026-12-24)

- [x] Fowleri artikkel loetud uuesti (digest, tsitaadid ≤125 tähemärki) ja võrreldud reference/spec-driven.html-ga
- [x] Uus allikas: GitHubi blogi 02.09.2025 (Den Delimarsky), kontrollitud (toolkit, Copilot, neli faasi)
- [x] Muudatused: tabeli rida spec-tase, Kiro näide, kaks avatud küsimust, allikad, RESOURCES, 0021 allikarida
- [x] Muud otsingutulemused jäeti välja (ei ole primaarallikad)
- [x] HISTORY, vaade, check_course, linkcheck, pikki kriipse ei ole
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 10: spec-kit ja Copilot (2026-12-24)

- [x] Kasutaja väide: spec-kit on GitHubi oma ja Copilot-arenduses levinud. Kontrollitud github/spec-kit repo ja README-ga
- [x] 0021 jaotis 1: Copilot-tee märkus ja "toolkit, mitte standard" (kontrollitud 2026-12-24)
- [x] HISTORY, vaade, check_course
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

## Partii 9: lõppkontroll ja privaatsus (2026-12-24)

Eesmärk: lahendada viimased avatud punktid (0025, 0027), kontrollida drafts ja learning-records kasutust ning eemaldada privaatsed tööprojektide nimed kursusest.

- [x] Kontrollid enne muudatusi: check_course PROBLEMS 0, linkcheck 0 katkist, reach ok
- [x] drafts/ ja learning-records/ loetud. Drafti mallid on projektidesse kopeeritud. Learning-records 0002 sisu on CLAUDE.md ja MISSION.md-s
- [x] 0025: kaks vastuolulist käsku asendatud ühe testitud suhtelise teega
- [x] 0027: Fowleri lause parafraseeritud, allikas kontrollitud (artikkel loetud 2026-12-24)
- [x] 0015 ja 0016: harjutuse lõpulause viitab oma projekti HISTORY.md-le
- [x] drafts/ ja learning-records/ liigutatud Prügikasti (taastatav)
- [x] NOTES.md avatud punktid uuendatud, HISTORY.md, vaade regenereeritud
- [ ] Commit ei ole tehtud (kasutaja ei palunud)
- [x] learning-records/0002 reegel "küsi enne missiooni muutmist" lisatud CLAUDE.md-sse (2026-12-24)

## Partii 8: 27 õppetunni keeleline ülevaade (2026-12-24)

Eesmärk: iga õppetund loetav, selge ja eesti keeles. Kontroll: estnltk (spell_check, check_translationese, check_punctuation, check_officialese vajadusel) iga lesson'i proosa kohta, siis käsitsi lugemine. Parandused ainult siis, kui vea või selgusetuse põhjus on tuvastatud. Sisu ja struktuur ei muutu.

- [x] Ekstraheeri lessonite proosa (ilma tabelite, koodi ja kviisiteta) scratchpadi
- [x] estnltk spell_check: kõik 763 õ/ä/ö/ü sõna lessonitest. Ei leidnud tõelisi vigu. Tõlkekeele kontroll (check_translationese) kõigi 27 lessoni proosal: tunnuseid ei leitud (tabelid, koodiplokid ja viktoriinid välja jäetud)
- [x] Käsitsi lugemine: kõik 27 lessonit, selgus, lausete loogika, mõistete järjekord, ristviited
- [x] Parandused: 0002, 0003 (pealkiri "Kaks küsimust"), 0004, 0006, 0008, 0009, 0010, 0011, 0012, 0015, 0016, 0017, 0018, 0019, 0021, 0023, 0024, 0026, 0027. Järgmise õppetunni rida ühtlustatud (0013-0026)
- [x] check_course.py (PROBLEMS: 0), linkide kontroll (1275, 0 katkist), HISTORY
- [x] 0006 arvud: 5+6=11 sünkroonitud, 11+9=20 kokku, kooskõla 0001 ja 0010 andmetega. Lisatud "Meie repos on kokku 20 agenti". Index: kustutatud lause "Serverit ega localhost-porti ei ole vaja."
- [ ] Lahtised, otsustamata: 0025 "Käivita: specify workflow run verify-gate.yml" vastuolu; 0027 "kahe kolmest" lause; inglise tsitaadid ilma tõlketa (0013, 0014, 0027)

## Partii 7: kontekstipõhised tühi projekt ja suur migratsioon eraldi õppetundidena (2026-12-23)

Uus järjekord: 0001-0016 nagu on. 0017 tühi projekt kontekstipõhiselt (uus), 0018 suur migratsioon kontekstipõhiselt (uus). Spec-moodul nihkub +2: 0019 spec enne koodi, 0020 spec kirjutamine, 0021 spec-kit lab, 0022 tühi projekt spec-kit'iga, 0023 olemasolev kood, 0024 versioonid, 0025 workflow, 0026 suur migratsioon spec-kit'iga, 0027 võrdlus ja otsus.

- [x] Ümbernumbrimine: 0017-0025 -> 0019-0027 (failid, viited, index, spec-driven, NOTES, RESOURCES, katsetused)
- [x] 0017 ja 0018 uued kontekstipõhised õppetükid (CLAUDE.md/AGENTS.md, docs/stack, docs/plans, LEAD.md, implementer/reviewer, verify, check-owners)
- [x] Spec-kit'i variantide 0022 ja 0026 kontekstipõhised jaotised asendatakse viitega uutele õppetükkidele
- [x] index (samm 3 ja 4, teekond), 0016 järgmine link -> 0017
- [x] check_course (27 õppetundi, PROBLEMS: 0), ahel, dashed, HISTORY, NOTES

## Partii 6: tühi projekt ja suur migratsioon eraldi õppetundidena (2026-12-23)

Eesmärk: kaks uut õppetundi, mõlemal spec-kit ja kontekstipõhine variant. Ümbernumbrimine.

Uus järjekord: 0019 lab, 0020 tühi projekt (uus), 0021 olemasolev kood, 0022 versioonid, 0023 workflow, 0024 suur migratsioon (uus), 0025 võrdlus ja otsus.

- [x] Ümbernimetamine 0020->0021, 0021->0022, 0022->0023, 0023->0025 (failid, pealkirjad, viited, index, spec-driven, NOTES, RESOURCES)
- [x] 0020 "Tühi projekt: stack ja alus" (uus)
- [x] 0024 "Suur migratsioon: faasid, characterization testid, moodulid" (uus)
- [x] Mallid: `templates/docs/stack/_template.md`, `templates/docs/specs/migratsioon-template.md`, README rida
- [x] Järgmise ahel, index, spec-driven viited, 0019 järgmine link
- [x] check_course (25 õppetundi, PROBLEMS: 0), ahel, dashed, HISTORY, NOTES, RESOURCES allikad

## Partii 5: verify-värav ja valmisdefinitsioon (2026-12-23)

- [x] Vaikeväärtus `templates/workflows/verify-gate.yml`, README jaotis ja tabelirida, 0022 viide, register 25 (suhteline tee `fa2fcd26`)

- [x] Shell verify-gate katsetatud (läbiv `2fd7b42b`, punane `fbc804e1`), registris read 23-24
- [x] 0022 jaotis 11 "Verify-värav workflow'sse" (YAML identne testitud failiga)
- [x] 0023 riskide punkt "Completed ei tähenda valmis"
- [x] Valmisdefinitsioon: review OK ja testid läbivad. Checker 0 probleemi, HISTORY

## Partii 4: harjutused 0001-0014 (2026-12-23)

Eesmärk: lisada harjutus ainult sinna, kus see annab õppijale midagi juurde (kontrollitav tulemus, praktiline samm). Ei lisa kõikjale.

- Lisa harjutus (jaotis enne "Kontroll arusaamisest", 4 sammu, oodatud tulemus): 0001, 0002, 0005, 0006, 0007, 0008, 0009, 0013, 0014
- Jäta: 0011 (õppetükis on juba mõõtmise kava jaotis), 0003, 0004, 0010 (on juba harjutus)
- Nimeta ümber: 0012 "Katse oma repos" -> "Harjutus: katse oma repos" (on juba harjutus)
- Pärast lisamist: jaotised ümber nummerdatud, sisemised "jaotis N" viited kontrollitud
- [x] check_course.py (23 õppetundi, PROBLEMS: 0), linkide ja dashede kontroll, HISTORY

## Partii 3: workflow käivitus, katsete tulemused õppetundides, õppekava audit (2026-12-23)

Eesmärk: (a) käivitada workflow scratch-koopias ja salvestada tulemused; (b) kirjutada katsetused tulemustega õppetundidesse; (c) auditeerida õppekava järjekord, eeldused, lingid ja harjutused, et saab järjest õppida.

- [x] Workflow run kuni review-spec gate (run 73cc8806, 14,19 krediiti). Status ja JSON loetud
- [x] Gate approve läbi `resume -i speckit_review_spec_verdict=approve` töötas (plan valmis, 18,48 krediiti)
- [x] Gate review-plan: approve, tasks ja implement valmis (completed, 53,76 kr)
- [x] Reject-tee testitud (run 14323b31, aborted, exit 1)
- [x] Sõltumatu kontroll: tsc exit 0, vitest 23 testi läbi (taustal, log: `/private/tmp/claude-501/s/942661982744/scratchpad/workflow-resume-2.log`)
- [x] Katsetuste tulemused lessonitesse: 0022 jaotis 10 (käivitused, gate, spec väljavõte), 0023 mõõtmised, 0019 viide, register `reference/katsetused.html`
- [x] Õppekava audit: index järjekord, iga õppetunni eeldused, "Järgmine" lingid, lingid õppetundide vahel, harjutuste ja kviiside sidusus, duplikaadid
- [x] Parandused: ümbernumbrimine 0020 to 0023, "Järgmine" ahel, indeks. Harjutuste ühtlustamise otsus jäi kasutajale
- [x] check_course.py (23 õppetundi, PROBLEMS: 0), HISTORY, NOTES

Lahtised: workflow'i plaan lisas tehnoloogiapinna (TypeScript, Fastify, PostgreSQL), kuna repos ei olnud koodi. See on õppetunni punkt: gate'is tuleb see märgata. Reject-tee (abort) ei ole testitud.

## Partii 2: spec-kit praktikas, olemasolev kood, versioonimine (2026-12-23)

Eesmärk: proovida spec-kit'i kohapeal (uvx specify-cli 1.5.1, scratchpad), lugeda lahtised lehed, ja lisada puuduvad juhendid: olemasolev kood, versioonimine/uuendamine, uue projekti algus.

- [x] Lugemata lehed loetud: installation, cli, upgrade, existing-projects, customization, evolving-specs, cheat-sheet, CHANGELOG, presets/extensions (verbatim lõigud)
- [x] Proov greenfield: `specify init <kaust> --integration copilot`. Ei loo `.git`-i. Loob 9 skilli `.github/skills/speckit-*`, `.specify/` ja constitution
- [x] Proov brownfield: `init --here --force` legacy repo'l. Lisas ainult `.specify/` ja `.github/skills/`; README, src, docs, copilot-instructions ei muutunud
- [x] Proov uuendus: muudetud skill blokeerib `upgrade` ilma `--force`-ita (exit 1); konstitutsiooni muudatus säilib; `--force` kirjutab skilli üle
- [x] 0019 parandus: `.specify/memory/constitution.md` tee, uuendamise rida, "Lugemata" lõik, praktilise proovi jaotis, uue projekti alguskontroll
- [x] 0021 "Spec-kit olemasoleval koodil" (uus, 3 kviisi, harjutus)
- [x] 0022 "Spec-kit versioonid, muutmine ja hooldus" (uus, 3 kviisi, harjutus)
- [x] index.html (22 õppetundi), reference/spec-driven.html lingid, RESOURCES.md, NOTES.md, HISTORY.md
- [x] `python3 tools/check_course.py` pärast muudatusi: 22 õppetundi, PROBLEMS: 0
- [x] Constitution agendist (2026-12-23): `/speckit-constitution` kolme põhimõttega scratch-koopias, 17,58 krediiti, muudeti ainult constitution.md
- [x] 0023 "Spec-kit workflow" (uus, 3 kviisi, harjutus); 0019 viide ja constitution'i alajaotis; index, spec-driven, RESOURCES, NOTES, HISTORY
- [ ] Workflow'i käivitus ja gate'ide test (ei tehtud, krediidid; vajab luba)
- [x] Kontrollid (2026-12-23): create-new-feature.sh (001, 002, git-haru ei tekkinud, --timestamp), init ei lisa mudelit ega MCP-d, workflow info ja YAML parse, dry-run puudub (ei käivitatud). Parandused 0019 ja 0022.
- [x] Parandus 2 (2026-12-23): 0019 `specs/NNN-nimi/`, constitution tee harjutuses, Fowleri haru lahti, "Mis see on, täpsemalt", workflow alajaotis, harjutuse oodatud tulemused; 0022 uus feature samas projektis ja harness-vastendus
- [ ] Commit ei ole tehtud (kasutaja ei palunud)

Lahtised pärast partii 2: persisting-specs.html lugemata; agendi-poolseid käske (/speckit-*) ei käivitatud (kasutavad mudelit; copilot CLI on olemas, loa ootel); `specify self upgrade` ei testitud (muudaks globaalset tööriista); konfliktiga `init --force` ei testitud (test ei tekitanud konflikti); spec-kit'i versiooniskeem specidele puudub dokumentatsioonis.

## Partii 1: tehtud

## Tehtud
- [x] Allikad loetud (Fowler, Thoughtworks, arXiv, Osmani, spec-kit quickstart, README, integrations, artifacts, Kiro dokumentatsioon)
- [x] `reference/spec-driven.html`: kolm lähenemist, tööriistade võrdlus, eelised, puudused, millal, tõendite tase
- [x] Õppetund 0017 "Spec enne koodi: mõisted ja tasemed" (3 kviisi, harjutus)
- [x] Õppetund 0018 "Spec kirjutamine" (EARS, halb vs hea, testitavus, 3 kviisi, harjutus)
- [x] Õppetund 0019 "Spec-kit praktikas" (Taskify näide, voog, kontrollpunktid, lab, 3 kviisi)
- [x] Õppetund 0020 "Võrdlus, eelised ja otsus" (võrdlustabelid, eelised ja puudused, tõendite tase, juhtumid, 3 kviisi)
- [x] `templates/docs/specs/_template.md` (EARS) ja `_naide-paeviku-otsing.md` (illustratsioon, märgitud)
- [x] Vana 0018-spec-kit-labor.html eemaldatud (asendatud 0019-ga)
- [x] `index.html` uuendatud (20 õppetundi, spec-driven juhend)
- [x] RESOURCES, NOTES, HISTORY
- [x] Kontroll: 0 probleemi, 20 õppetundi, 3 kviisi igas, 0 katkist linki, pikki kriipse ei ole

## Lahtised
- spec-kit: installation, cli, existing-projects, customization, cheat-sheet ja CHANGELOG lugemata.
- Tessl ja Kiro CLI praegune staatus kontrollimata. Thoughtworks Radar staatus ebaselge.
- Spec-kit'i praktikas proovimine on kasutaja otsus (0019 harjutus).
- Võrdlused on sünteesitud allikatest, mitte meie mõõtmistest.
