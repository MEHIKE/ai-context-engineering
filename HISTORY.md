# 2026-12-30 - Java post-quantum: skill ja referents

## Files Changed

- `templates/claude/skills/java-pqc/SKILL.md` ja `templates/github/skills/java-pqc/SKILL.md` (uued, versioon 1.1): read-only PQ valmiduse kontroll. Versioonitabel, RSA/EC/DH inventuur, prioriteet (võtmevahetus enne allkirju, sümmeetriline jääb), lõksud, versioonivärav.
- `templates/claude/agents/security.md` (versioon 1.2) ja `templates/github/agents/security.agent.md` (versioon 1.2): uus samm 4, PQ kontroll Java projektis, PQ leid on keskmine risk, mitte BLOCK.
- `reference/java-pqc.html` (uus, versioon 1): Java faktid katsetatud, artikli väited eraldi staatusega.
- `NOTES.md` punkt 13, `tasks/todo.md` (Partii 46), `vaade/`.

## Result

- Katsed: ML-KEM-768 ja ML-DSA-65 töötavad JDK 25 ja 26 peal, JDK 21 peal ei. Vaikimisi TLS grupid JDK 25 ja 26 peal ei sisalda `X25519MLKEM768`. ML-DSA-65 allkiri 3309 baiti, ML-KEM-768 krüptogramm 1088 baiti (artikli arvud klapivad). SLH-DSA ei ole JDK 25 ega 26 standardpakkujas. HKDF (`javax.crypto.KDF`) JDK 25-s jah, JDK 21-s ei.
- Test: security agent scratch-projektis (`release 25`, RSA, ECDH, SHA256withRSA, TLSv1.1, AES-128) kasutas skilli, tõi välja TLS 1.1 kõrge riskina ja PQ leiud keskmisena. Lähtekood ja pom jäid muutmata.
- Artikli väited, mis ei kinnitunud: NIST kuupäev (Federal Register: 14.08.2024), RFC 10024 (ei leitud), Cloudflare protsendid, brauseri ja CA seis. Need on referentsis eraldi märgitud.
- `tools/check_course.py`: PROBLEMS 0.

## Technical Details

- JDK 27 hübriidi käitumist ei katsetatud. Staatus tuleb otsingust (JEP 527, completed, release 27).
- Turvaagendi väljundis oli `.claude/.current-session-id` ja `.claude/logs/sessions.log` muutus. Need on Claude Code sessiooni failid, mitte agendi muudatus.
- Scratchpad: `pqc/` ja `pqc-proj/`. Projekti ei lisatud.

# 2026-12-30 - Java AOT: katsed ja referents

## Files Changed

- `reference/java-aot.html` (uus, versioon 1): JDK 25 AOT cache käsud, mõõtmine (63 ms vs 43 ms, sünteetiline rakendus), kehtivuse katsed, best practices, annotatsioonide selgitus, piirid, kuidas katset korrata.
- `reference/java-aot.html` versioon 2: artikli info (JDK 24 kolmeastmeline töövoog ja `JDK_AOT_VM_OPTIONS` kinnitatud JDK 25-s), GC reegel täpsustatud (compressed oops, mitte GC nimi, G1 → ZGC katsetatud), versioonide 24 kuni 28 jaotis, artikli väited eraldi märgitud kinnitamata.
- `NOTES.md` punkt 12.

## Issues Fixed

Kehtivuse oht: muudetud JAR samal teel koos vana cache'iga käivitas vana koodi ilma veateate või hoiatuseta. Reprodutseeritud kaks korda (in-place ja eraldi teel). Puuduva cache'i korral programm töötab edasi, logi on veaga.

## Result

- Küsimusele "kas Java AOT on hea otsus": jah lühiajalistes protsessides, ei pikaajalise teenuse jaoks (mõõtmata).
- Custom AOT annotatsioone ei soovitata: JDK-s neid ei ole.
- Skill ei tehtud. Kasutaja valis referentsi.
- `tools/check_course.py`: PROBLEMS 0.

## Technical Details

- JEP 483, 514 ja 515 openjdk.org lehed andsid HTTP 403 kõigil kolmel. Web-fetch agent teatas sama. JEP-faktid on otsingust ja mu katsetest, mitte allikast.
- Katsed: `javac --release 25`, `jar --create`, `java -XX:AOTCacheOutput` ja `-XX:AOTCache`, temurin 25.0.3. Kataloog classpath'is ei sobi treeninguks.
- Scratchpad: `aot/` (rakendus, cache, mõõtmise skript). Projekti ei lisatud.

## Files Changed

- `reference/java-moderniseerimine.html` (uus, versioon 1): õppelisa, mitte lesson. Sisu: agent ja skillid, Java 21 vs 25 kompilaatori maatriks, eemaldatud ja käitumise muutused, lõksud, kasutusnumbrid kuupäevaga, kuidas uuendada, piirid. Ei sisalda kviise.
- `lessons/0006-rollid-ja-load.html` (versioon 15): üks link "Edasi lugemiseks" loendisse.
- `NOTES.md` punkt 11, `tasks/todo.md` (Partii 44, samm 9).

## Result

- Otsus: lisa, mitte uus lesson 0029. Põhjus: lesson nõuab kolme kviisi, 84 + 3 = 87 ei jagu neljaga, tasakaalureegel läheb katki. Lisa ei muuda õppejärjekorda.
- `tools/check_course.py`: PROBLEMS 0. Referents on nav-skriptiga, ilma kviisita, kõik lingid lahenevad.

# 2026-12-29 - Java 25 skill, erinevuste otsing ja agendi skillide lugemine

## Files Changed

- `templates/claude/skills/java25-modernize/SKILL.md` ja `templates/github/skills/java25-modernize/SKILL.md` (uued, versioon 1.2): 22 kuni 25 finaalsed funktsioonid (`_`, flexible constructor bodies, ScopedValue, Gatherers), preview loend, eemaldatud API-d, 25 lõksud. Eeldab `java-modernize`.
- `templates/claude/agents/modernizer.md` (versioon 1.2): `skills:` plokk eemaldatud, agent loeb mõlema skilli failist Read-tööriistaga.
- `templates/github/agents/modernizer.agent.md` (versioon 1.2): loeb mõlemad skillid teelt.
- `RESOURCES.md`: uus jaotis "Java 21 vs 25: erinevused ja kasutus (2026-12-29)" ja Gaps-i rida.
- `cases/0005/java25/` ja `cases/0005/gradle25/` (uued): kolm varianti kumbagi, kood sama, `release 25`. `cases/README.md`: üks rida 25 variantide kohta.
- `NOTES.md` punkt 11, `tasks/todo.md` (Partii 44), `vaade/`.

## Issues Fixed

1. **Agent ei näinud skille.** `skills:` eelklaadimine ei toonud skille agendi konteksti (agent vastas "ei" mõlema kohta). Parandus: agent loeb skillid failist teelt. Sama tegi juba Copilot-versioon.
2. **Java 25 lõksud puudusid skillist.** Kontrollitud javac ja java 25 peal: `ScopedValue` ei päri lõimi (lapsilõim `bound: false`), `get()` ilma sidumata viskab `NoSuchElementException`. Lisatud `java25-modernize` skilli.
3. **Java 25 variant.** Kasutaja vastus: "kui on erinevusi palju, tekita". Erinevused otsiti eraldi (Oracle migratsioonileht ja keele kokkuvõte web-fetch agendiga, JEP-id, kompilaatoritest) ja leiti piisavalt palju, et eraldi skill on põhjendatud.

## Result

- Claude Code (`claude -p --agent modernizer`) scratch-projektis `release 25`: 4 leidu (`_`, flexible constructor, Gatherers, ScopedValue), sihtversioon 25 `pom.xml`-ist, preview-funktsioone ei soovitatud, failid muutumata.
- Copilot CLI (`copilot -p --agent modernizer --available-tools view glob grep skill`): samad 4 leidu, skill laadis, failid muutumata.
- `tools/check_course.py`: PROBLEMS 0.

## Technical Details

- Java 21 vs 25 kompilaatoritest (javac 25.0.3 temurin, javac 21.0.7 JBR): tabel RESOURCES.md-s. Kontrollitud testfailid asuvad scratchpad-is, projekti ei lisatud.
- Usage: JRebel 2026 küsitlus (Java 25 16%), Datadog 2026 tootmistelemeetria (Java 25 9%, kallutatud valim). Java 21 on endiselt enim kasutatav.
- Keised: `cases/0005/java25/` (Maven) ja `gradle25/` (Gradle) testitud JDK 25-ga: Maven 3 varianti (surefire 2, 3 ja 1 testi), Gradle 3 varianti `BUILD SUCCESSFUL`, launcher JVM 25.0.3. Testid jooksid scratch-koopiates, `cases/` ei saanud build-jäänuseid. Kopeerimisel tuli kaasa tühi `target/` kaust, eemaldatud. Pre-existing tühi `cases/0005/java/kontekst/target` (26.12) jäeti puutumata.

## Files Changed

- `templates/claude/agents/modernizer.md` (uus, versioon 1.0): read-only Java moderniseerija, mudel sonnet, laeb skilli `java-modernize`.
- `templates/claude/skills/java-modernize/SKILL.md` (uus, versioon 1.2): sihtversiooni leidmine, mustrite tabel allikatega (JEP), lõksud, protsess ja riskiklassid (`ohutu`, `testi vaja`, `ettepanek`).
- `templates/github/agents/modernizer.agent.md` ja `templates/github/skills/java-modernize/SKILL.md` (uus): Copilot peegel. Mudel on `TÄIDA`.
- `RESOURCES.md`: uus jaotis "Java moderniseerimine (2026-12-29)" allikatega ja uus rida Gaps-i.
- `tasks/todo.md`: Partii 43 plaan ja sammud.
- `NOTES.md`: avatud punkt 11.
- `vaade/`: `tools/md_vaade.py` genereeris uute mallide vaated ning uuendas RESOURCES ja HISTORY vaateid.

## Issues Fixed

Uus funktsioon, mitte parandus. Blogi "Stop Writing One-Line Strategy Classes" (Java 21) väited kontrolliti `javac` ja `java` peal enne skillisse panemist (scratchpad, projekti ei lisatud):

- `default` lõks: ilma `default`-ita annab `javac --release 21` veateate `the switch expression does not cover all possible input values`. Kinnitatud.
- Guardi järjekord: `this case label is dominated by a preceding case label`. Kinnitatud.
- `null` pattern switchis viskab `NullPointerException`. Kinnitatud.
- `--release 17` ei kompileeri pattern switchi. Kinnitatud.
- Tühi list: `getLast()` viskab `NoSuchElementException`, `get(size() - 1)` viskab `IndexOutOfBoundsException`. Kinnitatud, lisatud skillile v1.1 pärast proovikäivitust.

## Result

- Proovikäivitus (`claude -p --agent modernizer`, Claude Code 2.1.358, scratch-projekt, Java 21 `pom.xml`-ist): agent leidis 6 mustrit, märkis riskid ja ei muutnud ühtegi faili (räsid enne ja pärast).
- `tools/check_course.py`: PROBLEMS 0.
- Copilot CLI proovikäivitus: skill laadus, agent luges faile ja andis tabeli viiest grupist. Faile ei muudetud (räsid enne ja pärast). Enne kasutamist täida mudel.

## Technical Details

- Claude Code proovikäivitus tehti skilliga v1.0. V1.1 ja v1.2 muutsid ainult lõksude tekste ja riskireegleid, neid ei käivitatud uuesti.
- Copilot CLI 1.0.129 proovikäivitus: `copilot -p --agent modernizer --available-tools view glob grep skill --no-ask-user`. Esimene katse kukkus läbi: `--available-tools read search` ei tunne aliase nimesid ja keelas kõik tööriistad. Mudel templates'is on `TÄIDA`, testkoopias jäeti rida välja (vaikemudel).
- Text block lõks lisati v1.2 pärast Copilot-testi: ilma `\`-ta teisendus muudab stringi väärtust, Copilot märkis selle esialgu "ohutuks".
- Java 25 variante ei lisatud. Kasutaja vastus oli "kui vaja". Agent loeb sihtversiooni `pom.xml`-ist ja skill katab 16 kuni 21 mustrid, seega dubleerimist ei tulnud.
- Agendi väljundis on kaks lahtrit kirjutusveaga "(all)". Ei parandatud, jälgida.
- Agendi tööriistad on `Read, Grep, Glob`. Ta ei käivita kompilaatorit ega teste. Kinnitus käib verify-sammu kaudu.
- Kursuse keised on Java 21. Java 25 on LTS (Oracle, september 2025). Vt NOTES punkt 11.

# 2026-12-28 - README ja kontrollskripti tee

## Files Changed

- `README.md` (uus, versioon 1): kursuse sisu, kellele see on, projekti struktuur, alustamise järjekord, kontrolli ja vaate käsud, harjutuste käivitamine.
- `tools/check_course.py`: kõva kodutee `ROOT` asendatud asukohast tuletatud teega (`Path(__file__).resolve().parent.parent`). Tulemus: `PROBLEMS: 0`.

## Result

- Repo juur on kirjeldatud, uus külastaja näeb kohe sisu ja alustamise järjekorda.
- Avalikus repos ei ole enam kasutaja kodukausta teed.

# 2026-12-27 - Kviisi õige vastuse järjekord tasakaaluks

## Issues Fixed

1. **Õiged vastused kaldusid ühele kohale.** Kõigi 84 kviisi kokkuvõte oli küll ligikaudu tasakaalus (A 20, B 22, C 21, D 21), aga lessonites 0023 ja 0024 olid kõik kolm vastust B (BBB) ning seitsmes lessonis olid kaks sama tähte järjest. Lahendus: minimaalne ümberpaigutus, 7 vastust. Iga täht 21 korda, ühtegi lessonit, kus kõik kolm on samad, ja järjestikku samu tähti ei ole.

## Files Changed

- `lessons/0001`, `0002`, `0010`, `0017`, `0023`, `0024`, `0028`: vastuste tekstid vahetatud ja `data-correct` uuendatud, versioon +1. Küsimused ja selgitused jäid samaks.

## Result

- Tähed: A 21, B 21, C 21, D 21. Kohad (1..4): 21 igaüks.
- `check_course.py`: `PROBLEMS: 0`.
- Lessonites ei ole viiteid vastuse tähele, seega ümberpaigutus ei riku teksti.
# 2026-12-27 - Stack- ja spec-failid eraldi ridadele, lesson 0017 tsitaat loendiks

## Issues Fixed

1. **Stack-fail oli ühel real.** Markdown ühendab reavahetused ilma tühja reata üheks lõiguks, seega vaates ja lahti klõpsituna oli kõik ühel real. Lahendus: `docs/stack.md` näited loenditena (`- Keel: ...`), igal väitel oma rida.
2. **Lesson 0017 tsitaat oli ühel real.** Lahendus: sama tsitaat loendina, neli rida.

## Files Changed

- `cases/0017/kontekst/stack.md`: loend, neli rida.
- `cases/0022/spec/stack.md`: loend, kolm rida.
- `cases/0022/spec/docs/decisions/0001-stack.md`: ADR loendina, neli rida.
- `cases/0002/vibe/copilot-instructions.md`: kolm lauset eraldi ridadele.
- `cases/0017/spec/spec.md`, `cases/0025/spec_lahtine.md`, `cases/0025/spec_valmis.md`: R-read eraldi lõikudena (tühi rida vahel).
- `lessons/0017-kontekst-tuhi-projekt.html`: tsitaat loendina, versioon 15 → 16.

## Result

- `check_course.py`: `PROBLEMS: 0`.
- `kit_check.py` cases/0022 kaustal: exit 0.
- Sisu ei muutunud: sama tekst, ainult reavahetused.
# 2026-12-27 - Verify-näidetes mvnw asendatud mvn-ga

## Issues Fixed

1. **`./mvnw -q verify` ei käivitu kursuses.** `mvnw` faili ei ole üheski case-kaustas. Lahendus: näidetes ja case-andmetes `mvn -q verify`. Gradle rida `./gradlew check` on näidetes kõrval (0017, 0022).

## Files Changed

- `lessons/0017-kontekst-tuhi-projekt.html`: mvn rida, Gradle rida jääb. Versioon 15.
- `lessons/0022-tuhi-projekt-stack-ja-alus.html`: mvn rida, Gradle rida jääb. Versioon 17.
- `lessons/0026-suur-migratsioon.html`: tabeli käsud `mvn -q verify` ja `mvn dependency:tree`. Versioon 13.
- `cases/0026/kontekst/faasid.txt`, `cases/0026/spec/faasid.txt`: sama asendus, andmefail.
- `templates/docs/stack/_template.md`: `[TÄIDA: mvn -q verify]`.

## Result

- `check_course.py`: `PROBLEMS: 0`.
- `faas_check.py` koopias `faasid.txt`-iga: `OK: 5 faasi, igal AC ja verify`.
- `mvnw` ei esine enam üheski lessonis, referentsis, case'is ega mallis (välja arvatud ajaloo kirjed).

## Technical Details

- Mall: rea "Versioon: [TÄIDA: 1.0.0]" on projekti versiooni kohatäide, mitte malli enda versioon, seega malli versiooni ei tõstetud.
- Näidetes kasutatakse tavalist `mvn -q verify`, mitte `-s settings-tyhi.xml`. Viimane on ainult kursuse enda `cases/0005/java` jaoks.
# 2026-12-27 - Lesson 0017, 0022: Gradle käsk verify-näidetes

## Issues Fixed

1. **Verify-näites oli ainult Maven ja npm.** Gradle keis (`cases/0005/gradle`) kasutab `./gradlew check`. Lahendus: lisatud rida `./gradlew check` nii 0017 kui 0022 näitesse.

## Files Changed

- `lessons/0017-kontekst-tuhi-projekt.html`: Gradle rida näitesse, versioon +1.
- `lessons/0022-tuhi-projekt-stack-ja-alus.html`: Gradle rida näitesse, versioon +1.

## Result

- `check_course.py`: `PROBLEMS: 0`.
- Jäi lahendamata: näites ja 0026 `./mvnw -q verify` ei käivitu, sest `mvnw` ei ole kursuses (vt 2026-12-27 kirjed lesson 0005 kohta).
# 2026-12-27 - Lesson 0012: mudel kuulub agendi faili, mitte prompti

## Issues Fixed

1. **Baseline juhendis oli mudel prompti asjade hulgas.** Mudel on agendi faili frontmatteris (`model:`), mitte prompti osa. Lahendus: "mudel" asendatud sõnaga "agendi faili mudel" kolmes kohas (kirjutamise samm, "ei muuda" loend, kuupäeva ja mudeli märkus).

## Files Changed

- `lessons/0012-mootmine.html`: kolm sõnastuse muudatust, versioon 12 → 13.

## Result

- `check_course.py`: `PROBLEMS: 0`.
# 2026-12-27 - Lesson 0013: katse.py ja kriteerium.py eemaldatud

## Issues Fixed

1. **Kaks skripti ei teinud midagi, mis oleks väärt kopeerimist.** `kriteerium.py` trükkis fikseeritud rea ja käivitas `katse.py`. `katse.py` arvutas mediaani ja kattumise kõvasti kirjutatud andmetest. Lahendus: skriptid eemaldatud (`cases/0013` kaust oli ainult nende kahe failiga, kaust eemaldatud). Õpilane arvutab tulemuse ise ja lessonis on näide tekstina.
2. **Kriteeriumi sõnastus oli sama ebatäpne kui 0012-s.** "mediaan on 20% parem" asendatud sõnaga "aeg on 20% lühem".

## Files Changed

- `cases/0013/katse.py`, `cases/0013/kriteerium.py`: eemaldatud. Varukoopia job-kaustas.
- `lessons/0013-juhend-on-hupotees.html`: skriptide väljundite asemel näide tekstina, "Käivita katse ja kriteerium" asendatud käsitsi arvutusega, versioon 8 → 9.

## Result

- `check_course.py`: `PROBLEMS: 0`. Lessonis ei ole enam viiteid skriptidele.
# 2026-12-27 - Lesson 0012: miks aeg võiks lüheneda ja miks ka mitte

## Issues Fixed

1. **Lessonis ei olnud põhjust, miks muudatus peaks aega lühendama.** Lisatud lõik harjutuse juurde: test-käsk võib vähendada ringe, aga lisab igale ringile testi aja. Mõju suunda näitab ainult mõõtmine.

## Files Changed

- `lessons/0012-mootmine.html`: kaks lõiku harjutuse ülesande järel, versioon 10 → 11.

## Result

- `check_course.py`: `PROBLEMS: 0`.
# 2026-12-27 - Lesson 0012: baseline samm-sammult

## Issues Fixed

1. **Lessonis ei olnud kirjas, kuidas baseline mõõdetakse.** Ainult "mõõda viis korda" ja "kirjuta, kuidas mõõdetakse". Lahendus: jaotisse 4 lisatud "Baseline samm-sammult" (seitse sammu) ja lõik, mida baseline ja muudatuse vahel ei muuda.

## Files Changed

- `lessons/0012-mootmine.html`: uus alajaotis "Baseline samm-sammult", versioon 9 → 10.

## Result

- `check_course.py`: `PROBLEMS: 0`.
- Samm "uus sessioon" viitab sõnastikule (`fresh-session`) ja õppetunnile 0008.
# 2026-12-27 - Lesson 0012: mõõtühik ja aja lühenemise valem

## Issues Fixed

1. **Lessonis 0012 ei olnud ühikut.** Arvud (baseline mediaan 16, muudatus mediaan 12) ei öelnud, kas need on minutid, sekundid või muu. Lahendus: harjutuse mõõtmised on ajavõtt minutites (min), kirjas lessonis ja mõlemas skriptis.
2. **"kiirem 25%" oli ebatäpne.** Arv (16 - 12) / 16 on aja lühenemine, mitte kiiruse tõus. Kiirus on 16 / 12 = 1,33, ehk 33% suurem. Lahendus: nimetus "aja lühenemine", OTSUS "aeg lühenes (>=20%)", valem ja näide lessonis.

## Files Changed

- `lessons/0012-mootmine.html`: ühiku ja valemi lõik enne harjutust, väljundid ja nimetused uuendatud, versioon 8 → 9.
- `cases/0012/mediaan.py` ja `cases/0012/kriteerium_viieaga.py`: ühik min, nimetus "aja lühenemine". Väljundid lessonis on nendest käivitustest.

## Result

- Skriptid annavad: "baseline mediaan 16 min, muudatus mediaan 12 min, aja lühenemine 25%" ja "OTSUS: aeg lühenes (>=20%)".
- Valem kontrollitud: (16 - 12) / 16 = 25%, 16 / 12 = 1,33. Uuringu 55,8% on arvutatud: (160,89 - 71,17) / 160,89 = 55,8%.
- `check_course.py`: `PROBLEMS: 0`.

## Technical Details

- Sõnastus "kiirem" jäi lessonis ainult küsimusena ("teeb agendi tööd kiiremaks?"). Otsuse tekst on nüüd "aeg lühenes".
# 2026-12-27 - Guide vs sensor, hook-näide 0009-s, spec lukus 0025-s

## Issues Fixed

1. **Kursusest puudus guide/sensor jaotus.** Lisatud glossary-sse guide (feedforward), sensor (feedback) ja computational/inferential kontroll. Allikas: Böckeler, "Harness engineering for coding agent users", 2026-04-02, loetud täies ulatuses.
2. **PreToolUse hook oli nimetatud, aga näidet ei olnud.** Lisatud 0009-sse hook, mis blokeerib `.env` faili lugemise ja muutmise (exit 2). Skript testitud: `.env` ja `.env.local` blokeeritud, `.env.example` ja `src/app.py` lubatud. Bash-käsk `cat .env` ei ole selle hooki poolt kaitstud, kirjas.
3. **Kinnitatud spec ei olnud tehniliselt lukus.** Lisatud 0025-sse lõik spec lukustamisest pärast kinnitust (sama hook mehhanism). Allikas: praktiline näide, Fernandes 2026-10-16, repo kontrollimata.

## Files Changed

- `reference/glossary.html`: 3 rida (guide, sensor, computational ja inferential), versioon 7 → 8.
- `lessons/0009-load-ja-saladused.html`: hook-lõik ja skript enne harjutust, Claude Code hooks allikas. Versioon +1.
- `lessons/0025-spec-kit-workflow.html`: spec lukus pärast kinnitust. Versioon +1.
- `RESOURCES.md`: uus jaotis "Harness ja kontroll" (Böckeler, Claude Code hooks, Fernandes).

## Result

- `check_course.py`: `PROBLEMS: 0`. Kõik lingid sihivad olemasolevat faili.
- Kirjavahemärgid: pikki kriipse ei ole.

## Technical Details

- Hooks-doc loeti alamagendi kaudu. PreToolUse osa tsiteeritud: exit 2 blokeerib, stderr läheb Claude'ile. Stop-hooki osa ei ole kasutatud. Lehel ei ole kuupäeva.
- Böckeleri artikkel: tsitaadid lühendatud allika piirangu tõttu, sõnastus parafraseeritud.
- Nerviz/Fernandes artikli repo ja väited ei ole kontrollitud. Tema hinnangud (kulu, ajad) ei ole lessonites.

# 2026-12-27 - Lesson 0005: Maveni käsk tühja settings-failiga

## Issues Fixed

1. **Lessoni Maveni käsk ei arvestanud kättesaamatut mirror'it.** Lahendus: käsk on `mvn -q -s settings-tyhi.xml verify`, settings-fail on lingitud vaatele.

## Files Changed

- `lessons/0005-kontrolltsukkel.html`: Maveni käsk ja settings-faili link, versioon 14 → 15.

# 2026-12-27 - Tühi Maveni settings Java keisi jaoks

## Issues Fixed

1. **Java keisi ei saa Maveniga käivitada, kui `~/.m2/settings.xml` viitab kättesaamatule mirror'ile.** Lahendus: `cases/0005/java/settings-tyhi.xml` (tühi seadistus), käsk `mvn -q -s settings-tyhi.xml verify`. Käsk on dokumenteeritud `cases/README.md`-s.

## Files Changed

- `cases/0005/java/settings-tyhi.xml`: uus fail, tühi `<settings/>`.
- `cases/README.md`: käsu rida Java keisi kohta.

## Result

- `mvn -q -s settings-tyhi.xml verify` koopias (spec): exit 0, 3 testi rohelised.

# 2026-12-27 - Gradle keis 0005 (Java keis Gradle'iga)

## Issues Fixed

1. **Java keis oli ainult Maven'iga.** Gradle on tänapäeval levinum. Lisatud `cases/0005/gradle/` kolme variandiga (kontekst, spec, vibe), samad Java lähtefailid kui `cases/0005/java/`. Java keist ei muudetud.

## Files Changed

- `cases/0005/gradle/{kontekst,spec,vibe}/`: `build.gradle.kts` (Java 21, JUnit 5.11.4, nagu pom.xml), `settings.gradle.kts`, `src/`, Gradle wrapper (`gradlew`, `gradlew.bat`, `gradle/wrapper/`).
- `tools/md_vaade.py`: KOODIFAILID +`*.kts`, `*.gradle`, `*.properties`, `gradlew`, `gradlew.bat`; KEEL +4 vastet. +25 vaadet, `gradle-wrapper.jar` on binaarfail ja vaadet ei ole.
- `lessons/0005-kontrolltsukkel.html`: Gradle lause ja link `build.gradle.kts` vaatele, versioon 14.
- `cases/README.md`: üks rida 0005 kahe build-tööriista kohta.

## Result

- `./gradlew check`: kõik kolm varianti rohelised. kontekst 2 testi, spec 3, vibe 1. Testide arv klapib Java variantidega.
- `mvn -q verify` (Java spec): 3 testi rohelised. Lesson 0005 Maven käsk on nüüd kinnitatud.
- `check_course.py`: `PROBLEMS: 0`.

## Technical Details

- Maven ei jooksnud varem, sest `~/.m2` settings viitab mirror'ile `patton.estpak.ee`, mis siit ei vasta. Maven Central on kättesaadav. Test tehti tühja settings-failiga temp-koopias.
- Gradle testid ja Maven testid tehti koopiates (`tmp`), kursuse kaustas ei ole `build/` ega `target/` kaustu.
- `cases/0005/java/kontekst/target/` on tühi kaust, mis oli enne seda tööd. Jäeti puutumata.
- Gradle wrapper versioon: 9.4.1.

# 2026-12-27 - Lesson 0005 Java viide ja lesson 0027 paevik.py lähim näide

## Issues Fixed

1. **Lesson 0005 viitas käsule `./mvnw -q verify`, mida ükski case ei sisalda.** Lahendus: käsk on `mvn -q verify` ja sõna "Javas" juures viide `cases/0005/java/spec/pom.xml` vaatele (JUnit 5 on pom.xml-is). Muudetud ainult see lause.
2. **Lesson 0027 mainis `paevik.py`-d, mida 0027 kaustas pole.** Lahendus: link lähimale näitele `cases/0019/kontekst/paevik.py` (sama päeviku otsing, uuemad enne). Nimi ja asukoht erinevad: plaanis on `src/paevik.py` ja `otsi()`, caseides juurkaustas `paevik.py` ja `search()`.

## Files Changed

- `lessons/0005-kontrolltsukkel.html`: Java lause, versioon +1.
- `lessons/0027-pilet-plaaniks.html`: paevik.py link, versioon +1.

## Result

- `check_course.py`: `PROBLEMS: 0`. Kõik lingid sihivad olemasolevat faili.
- Lingitamata mainimisi 3 → 2 (kaks `c.txt` git-väljundis, lesson 0016).

## Technical Details

- `mvn -q verify` ei käivitunud selles keskkonnas: Maveni mirror `patton.estpak.ee` ei vasta. Käsku pole kinnitatud, pom.xml on olemas ja JUnit 5 on seal.
- Java pom.xml on kõigis kolmes variandis (kontekst, spec, vibe) identne.
- Gradle varianti ei ole tehtud. See nõuaks uut keisi (build.gradle ja kood), seega ainult kinnituse korral.

# 2026-12-27 - plan.md kontseptsioon lingiti plaani malli vaatele

## Issues Fixed

1. **plan.md glossaris ja plaani mall lehel polnud klõpsatav.** Mõlemad lehed kirjeldavad Copilot CLI plaanifaili, mis ei ole kursuse failis. Lahendus: nimi lingiks `templates/docs/plans/_template.md` vaatele. Kontseptsioon on kirjas, aga nime saab avada.

## Files Changed

- `reference/glossary.html`: plan.md link, versioon 6 → 7.
- `reference/plan-template.html`: plan.md link, versioon 1 → 2.

## Result

- `check_course.py`: `PROBLEMS: 0`.
- Lingitamata mainimisi 5 → 3 (kaks `c.txt` git-väljundis, `paevik.py` 0027).

# 2026-12-27 - Faililingid lessonites ja referentsites, cases/0005 Java ja TypeScript koodi vaade

## Issues Fixed

1. **cases/0005 Java ja TypeScript kood polnud vaates.** `tools/md_vaade.py` KOODIFAILID ei katnud `.java`, `.ts`, `.xml` ega `.project`, nii et neid ei saanud avada. Lahendus: lisatud globid ja `KEEL` vasted. `.project` (punktiga algav fail, suffix puudub) võetakse nime järgi. Tulemus: 25 uut vaadet (19 Java, 6 TypeScript).
2. **Failinimed lessonites ja referentsites olid lingita.** Lisatud 112 linki vaadetele. Linkiti ühese vastega nimed ja kontekstist selge vaste. Üldised spec-kit nimed (`spec.md`, `plan.md`, `tasks.md`, `constitution.md`) lingiti labori näitele `cases/0021`. Jäi 5 mainimist, mida ühe failiga ei saa siduda: kaks `c.txt` rida git-väljundis, `paevik.py` kaustas, kus teda pole, ja kontseptsiooni `plan.md` glossaris ja plan-template'is.

## Files Changed

- `tools/md_vaade.py`: KOODIFAILID +4 globi, KEEL +4 vastet, `KEEL[allikas.suffix or allikas.name]`.
- `vaade/`: genereeritud uuesti. +25 koodivaadet, `vaade/index.html` register. Olemasolevad vaated muutumata (diff).
- `lessons/` (22 lessonit: 0001 kuni 0005, 0007 kuni 0010, 0014 kuni 0016, 0018 kuni 0021, 0023 kuni 0028): failinimed `<code>`-s ja `<pre>` plokkides lingiks vaatele, versioon +1, kuupäev 2026-12-27.
- `reference/` (ab-test-setup, long-task-harness, projekti-struktuur, katsetused, spec-driven): sama muster.
- `tasks/todo.md`: partii 40 plaan ja staatus.
- `NOTES.md`: avatud punkt 8 uuendatud.

## Result

- `check_course.py`: `PROBLEMS: 0`.
- Kõik 958 `<a href>` link lessonites ja referentsites sihivad olemasolevat faili.
- Vaated, mida ei lingi ükski lesson ega referents: 168 → 157. Uued koodivaated lisasid 25, 36 vaadet on nüüd lingitud.

## Technical Details

- Vaste valik: kui nimi on mitmes kaustas, valiti õppetunni case-kaust (`cases/NNNN/`), kui see on ainult üks. Variandikaustad (kontekst, spec, vibe) eristati eelneva sektsioonipealkirja järgi: 0005 "Keis 2: kontekstipõhine" ja "Keis 3: spec-driven", 0001 "Variant 1" ja "Variant 2". Referentsi nimed (`HISTORY.md`, `copilot-instructions.md`, `tools/check-owners.sh`) on mallikausta ainus vaste.
- `docs/stack.md` projektipuus → `templates/docs/stack/_template.md`, sama alias mis `md_alias()` genereerimisel.
- Spec-kit üldnimed (`spec.md`, `plan.md`, `tasks.md`, `constitution.md`) on mitme kausta vaste. Valik: labori näide `cases/0021/spec/specs/001-paeviku-otsing/` ja `cases/0021/kontekst/.specify/memory/constitution.md`. Need on valik, mitte ainus vaste.
- Kviisinupud (`<button>`) ja olemasolevad `<a>` lingid jäid puutumata (`check_course.py` reegel nupus lingi kohta).
- `cases/0005/java` vaated on olemas, aga lesson 0005 neid ei linki. Tekstis on ainult `./mvnw -q verify`.
- Ei commit'itud: kursuse kaust on kodu-repo `??` all ja repos pole ühtegi commit'i.

# 2026-12-26 - Lesson 0009: permissions JSON korralikult vormindatud

## Issues Fixed

1. **JSON oli kogu rea pikkune ja raskesti loetav** (`{"permissions": {"allow": [...], "deny": [...]}}`). Lahendus: 2-tühikuline taane, iga väärtus omal real. Sisu ei muutunud (kontrollitud `json.loads` võrdlusega).

## Files Changed

- `lessons/0009-load-ja-saladused.html`: JSON-plokk, versioon 21 → 22.
- `cases/0009/kontekst/settings.json`, `cases/0009/vibe/settings.json`: sama vormindus.
- `vaade/`: genereeritud uuesti.

## Result

- Kõik kursuse permissions-JSON-id on nüüd sama vormindusega.
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-26 - Lesson 0009: lede sõnastus ("sattuda" → "jõuda")

## Issues Fixed

1. **Lede lõpus oli "kuhu saladused ei tohi sattuda".** Kasutaja ei tunne seda väljendit. Lahendus: "kuhu saladused ei tohi jõuda".

## Files Changed

- `lessons/0009-load-ja-saladused.html`: lede, versioon 20 → 21.

## Result

- Sõna "sattuda" ei ole enam kursuses. `check_course.py`: `PROBLEMS: 0`.

# 2026-12-26 - Lesson 0009: "kitsas luba" ja "kõige kaitse" selgemaks

## Issues Fixed

1. **Lesson 0009 sõnastus "kitsas luba", "kitsa loa", "kõige kaitse" ei olnud eesti keeles arusaadav.** Lahendus: "täpne luba", "keeld (deny) ei ole kogu kaitse", "kuhu saladused ei tohi sattuda". Sama mõte kõigis kohtades: "kitsas" → "täpne", "Kitsenda" → "Piira", "laiad reeglid" → "liiga üldised reeglid" (eelmises sammus).
2. **Referents `ab-test-setup` samas mõttes:** "Lubad seadista kitsalt" → "Load seadista täpselt".

## Files Changed

- `lessons/0009-load-ja-saladused.html`: lede, pealkiri, harjutus, küsimused ja selgitused, versioon 19 → 20.
- `reference/ab-test-setup.html`: üks lause, versioon tõstetud.
- `vaade/`: genereeritud uuesti.

## Result

- Lessonis 0009 ja referentsis `ab-test-setup` ei ole enam sõnu "kitsas", "kitsa" ega "kitsalt" selles tähenduses.
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-26 - Sõnastik: "context rot" eesti keeles, inglise vaste sulgudes

## Issues Fixed

1. **Termin "context rot" oli ainult inglise keeles ja seletus oli lühike.** Lahendus: nähtav termin "konteksti lagunemine (context rot)" glossaris, lessonis 0008 (pealkiri) ja viidetes lessonis 0003, 0008 ning referentsis `session-hygiene`. Anchor `context-rot` jäi samaks, et lingid ei katkeks. Definitsioon: "Kui kontekstis olevate tokenite arv kasvab, langevad mudeli täpsus ja meenutamine."

## Files Changed

- `reference/glossary.html`: termin ja definitsioon, versioon tõstetud.
- `lessons/0008-sessiooni-hugieen.html`: pealkiri, sõnastiku link, versioon tõstetud.
- `lessons/0003-konteksti-eelarve.html`: sõnastiku link, versioon tõstetud.
- `reference/session-hygiene.html`: sõnastiku link, versioon tõstetud.
- `vaade/`: genereeritud uuesti.

## Result

- Termin on eesti keeles, inglise vaste sulgudes.
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-26 - Lesson 0007: mudelitabel HTML-tabelina

## Issues Fixed

1. **Lesson 0007 mudelitabel oli `<pre>`-plokis markdown-stiilis.** Torud ja veerud ei joondunud. Lahendus: päris HTML-tabel (`<table>`) samade ridade ja veergudega, nagu 0006 harjutuses.

## Files Changed

- `lessons/0007-mudeli-valik.html`: tabel HTML-tabelina, versioon 10 → 11.

## Result

- Kursuses on `<pre>`-plokke, mis sisaldavad tabelit, nüüd ainult üks: git-i graafi väljund lessonis 0016 (`|\`). See ei ole tabel, jäi muutmata.
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-26 - Rollitabel: üks ühine märge, eraldi silte ei ole

## Issues Fixed

1. **Iga rolli juures oli eraldi silt "(Claude / Copilot)", kuigi kõigil rollidel on sama vastutus ja sama failinimi.** Eelmine muudatus oli liiga keeruline. Lahendus: rollinimed tagasi lihtsaks tekstiks; tabelist ette üks lõik, mis ütleb, et rollid on Claude'is ja Copilot'is samad, ja näitab mõlema kausta failiteed.

## Files Changed

- `reference/agentide-komplektid.html`: rollide read tagasi lihtsaks, lisatud ühine märge, versioon 4 → 5.

## Result

- Tabel on lühem. Failiteed on ühes kohas.
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-26 - Rollitabel: Claude ja Copilot mõlemad

## Issues Fixed

1. **Rollitabelis oli nähtav ainult "(Copilot)".** Claude'i fail oli lingitud rolli nimel, aga lugeja ei näinud, et see on Claude'i fail. Lahendus: igal rollil silt "(Claude / Copilot)" ja mõlemad lingid nähtavad (nt `analyst (Claude / Copilot)`). Kõigi 11 rolli failid on olemas mõlemas kaustas (`templates/claude/agents/`, `templates/github/agents/`).

## Files Changed

- `reference/agentide-komplektid.html`: 11 rolli silt ja lingid, versioon 3 → 4.

## Result

- Iga rolli juures on näha, kumb tööriist ja millise failiga. Vastutuse veerud ei muutunud.
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-27 - SDD artiklitest: jõustamine, ülevaatus enne diffi, steering, spec-teater, Radar, omaduspõhine test

## Issues Fixed

1. **Jõustamine vs palumine puudus.** Lisatud lessonisse 0019 (h3 "Palu vs piira"): reegel, mida ainult palutakse, ei ole piir; `deny`, CI ja test on piirid.
2. **Ülevaataja ei loe spec-i enne diffi.** Lisatud lessonisse 0020 (h3 "Ülevaataja loeb spec-i enne diffi").
3. **Püsireeglid ja ülesande spec olid segi.** Lisatud lessonisse 0022 (h3 "Püsireeglid ja ülesande spec").
4. **Thoughtworks Radar puudus kursusest.** Lisatud lessonisse 0028: OpenSpec on Trial ringis (nov 2026 uuendus), allikas Thoughtworks.
5. **Spec-teater puudus kursusest.** Lisatud lessonisse 0028 (h3 "Spec-teater: märgid") riskide jaotisse, mis on artikli autori termin.
6. **Omaduspõhine test puudus kursusest.** Lisatud referentsi `verification-checklist` (jaotis "Omaduspõhine test"), allikas Hypothesis dokumentatsioon.

Artiklitest jäeti välja kinnitamata numbrid ja turundusväited (vt eelmine vastus).

## Files Changed

- `lessons/0019-spec-enne-koodi.html`: versioon 9 → 10.
- `lessons/0020-spec-kirjutamine.html`: versioon 10 → 11.
- `lessons/0022-tuhi-projekt-stack-ja-alus.html`: versioon 14 → 15, allika viide korrigeeritud (enterprise artikkel, 2026-11-16).
- `lessons/0028-voordlus-ja-otsus.html`: versioon 10 → 11, Radar ja spec-teater, allikate loend.
- `reference/verification-checklist.html`: versioon 3 → 4, omaduspõhise testi jaotis, allikas.
- `vaade/`: genereeritud uuesti.

## Result

- Kõik lisatud väited on kas kinnitatud (Radar, Hypothesis, METR, DORA) või märgitud sekundaarsena (Wasowski artiklid).
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-27 - Lessonid 0002, 0015, 0017: viited uutele referentsijaotistele

## Issues Fixed

1. **Uued referentsijaotised (rutiinid, PR-i haldus, brauseri kontroll, juhendi kihid) ei olnud lessonitest leitavad.** Lahendus: lisatud link "Edasi lugemiseks" loendisse: 0015 (arendusvoog jaotised 9 ja 10), 0017 (kontrolliloend, brauseri kontroll), 0002 (projekti struktuur, jaotis 8).

## Files Changed

- `lessons/0002-juhendite-kihid.html`: link, versioon tõstetud.
- `lessons/0015-arendusvoog-ja-sisseviimine.html`: link, versioon tõstetud.
- `lessons/0017-kontekst-tuhi-projekt.html`: link, versioon tõstetud.
- `vaade/`: genereeritud uuesti.

## Result

- Lessonist 0002, 0015 ja 0017 saab minna uutele jaotistele. Lessonite sisu ei muutunud.
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-27 - Rutiinid, PR-i haldus, brauseri kontroll ja juhendi kihid eraldi failidesse

## Issues Fixed

1. **Artikli 12 punktist puudusid kolm praktikat kursusest:** ajastatud rutiinid (punkt 5), PR-i haldus (punkt 9) ja brauseri e2e kontroll verify-s (punkt 4). Lahendus: uued jaotised referentsides.
2. **Juhendi kihtide eraldamine ei olnud näidetega selgelt lahti kirjutatud.** `@`-import oli juba lessonis 0002, aga PRODUCT.md, DESIGN.md, SECURITY.md ja stack.md näidet ei olnud. Lahendus: lisatud jaotis projekti struktuuri referentsis.

## Files Changed

- `reference/arendusvoog.html`: jaotised 9 "Ajastatud rutiinid" ja 10 "PR-i haldus", allikate rida, versioon 4 → 5.
- `reference/verification-checklist.html`: jaotis "Kasutajaliidese kontroll brauseris" (Playwright näide ja kontrollid), allikate rida, versioon 2 → 3.
- `reference/projekti-struktuur.html`: jaotis 8 "Juhendi kihid eraldi failidesse", versioon 4 → 5.
- `vaade/`: genereeritud uuesti.

## Result

- Rutiinide, PR-i haldamise ja e2e kontrolli kirjeldused tuginevad ametlikele Claude Code ja Playwright dokumentidele (kontrollitud 2026-12-27). Allikad on lehel nimetatud.
- `check_course.py`: `PROBLEMS: 0`.
- Lessoneid ei muudetud. Viited lessonitest nendele jaotistele on vajaduse korral järgmine samm.

## Technical Details

- PR Steward: avalik beta Team ja Enterprise plaanidel; /steward käivitab kasutaja ise ja töötab kuni seitse päeva (kohalik skill-kirjeldus).
- Rutiin on research preview; ajastus miinimum tund.
- `CronCreate` ja `/loop` on sessioonipõhised. Selle kohta ei kontrollitud `/loop` eraldi dokumentatsiooni.
- `@`-impordi süntaksi ei kontrollitud sel sessioonil uuesti; see põhineb lessonil 0002.

# 2026-12-26 - Komplekt C: lead sama tingimusega kui B

## Issues Fixed

1. **Komplektis C puudus lead, kuigi B-s on.** Reegel (lessonis 0015, jaotis 4): lead on vajalik ainult siis, kui tööriistal endal ei ole sisseehitatud juhtimist. See tingimus kehtib mis tahes mitme agendi komplektile, mitte ainult B-le. C-s on mitu agenti ja need käivitatakse järjest, seega lead'i puudumine ei olnud põhjendatud. Lahendus: C-le lisatud "lead (ainult siis, kui tööriist ei juhi ise)".

## Files Changed

- `reference/agentide-komplektid.html`: C rollide rida, versioon 2 → 3.

## Result

- B ja C kasutavad sama lead'i tingimust. Kui tööriist ei juhi ise, lisa lead; kui juhib (`/fleet`, agent teams), lead ei ole vaja.
- Referentsi ei genereerita vaatesse, seega `vaade/` ei muutunud.

# 2026-12-26 - Lesson 0006 ja 0009: selgem eesti keel ("laia rea", "laiad reeglid")

## Issues Fixed

1. **"Laia rea" ei ole eesti keeles arusaadav.** Lesson 0006 harjutuses oli "Käivita kontroll laia rea peal" ja "sama laia rea tööriistad". Lahendus: "Tee kolm faili, mille tööriistade loend on sama: kõik implementeri tööriistad". Samas lõigus "sama rida" → "sama tööriistade loend", "variant 1 ridu" → "variant 1 tööriistade loendeid".
2. **Sama mõte lessonis 0009.** "Laiad reeglid" ja "laiad allow-reeglid" → "liiga üldised reeglid" ja "liiga üldised allow-reeglid", sh viktoriini selgitus.

## Files Changed

- `lessons/0006-rollid-ja-load.html`: sõnastus harjutuses ja kontrollis, versioon 13 → 14.
- `lessons/0009-load-ja-saladused.html`: sõnastus, viktoriini selgitus, versioon 17 → 19.
- `vaade/`: genereeritud uuesti.

## Result

- Lessonites 0006 ja 0009 ei ole enam sõna "laia" ega "laiad".
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-26 - Lesson 0006: tööriistade tabel HTML-tabelina

## Issues Fixed

1. **Lesson 0006 tööriistade tabel oli `<pre>`-plokis markdown-stiilis.** Veerud ei joondunud, sest read olid erineva pikkusega ja tabel ei ole fikseeritud laiusega font. Lahendus: päris HTML-tabel (`<table>`) kolme rolliga; veergude pealkirjad ja sisu jäid samaks.

## Files Changed

- `lessons/0006-rollid-ja-load.html`: tabel HTML-tabelina, versioon 12 → 13.
- `HISTORY.md`: kirje.
- `vaade/`: genereeritud uuesti.

## Result

- Tabel kuvatakse korrektselt veergudena; lehe `table`-stiil ja mobiilivaate kerimine kehtivad ka sellele.
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-26 - Lesson 0006: tööriistad eraldi ridadel

## Issues Fixed

1. **Lesson 0006 harjutuses olid agendi nimi ja `tools:` samal real** (`lint-check:  tools: ...`). Kasutaja nõue: pärast koolonit algav sisu peab olema uuel real. Lahendus: Claude'i ja Copilot'i plokkides on nimi omal real ja `tools:` järgmisel real, taandega.

## Files Changed

- `lessons/0006-rollid-ja-load.html`: mõlemad koodiplokid, versioon 11 → 12.
- `HISTORY.md`: kirje.
- `vaade/`: genereeritud uuesti.

## Result

- Mõlemad plokid on loetavad: nimi ja tööriistad on eraldi ridadel. Sisu ei muutunud.
- `check_course.py`: `PROBLEMS: 0`.

# 2026-12-26 - Claude ja Copilot sildid lessonites ja referentsides

## Issues Fixed

1. **Lessonis 0001 olid Copilot-agendi süntaks ja tekst ilma sildita.** Lahendus: "Copilot-agendi frontmatteris" ja "Kaks Copilot-agenti" koos koodiplokiga.
2. **Lessonis 0003 olid `.claude/`-failid ja skill ilma sildita.** Lahendus: lõigu algusesse "Claude:".
3. **Lessonis 0009 oli Claude'i seadete harjutus ilma sildita.** Lahendus: "Claude: vaata oma settings-faili."
4. **Lessonis 0022 ei öeldud, millist agenti spec-kit'i käsud puudutavad.** Lahendus: platvormimärge (Copilot CLI, `.github/skills/`) ja viide spec-kit'i integrations-lehele (0023).
5. **Referendis `ticket-plan` olid mudelinimed (`sonnet`, `haiku`) ilma sildita.** Lahendus: "Claude: ..." ja Copilot'i vaste ("sama aste"), mis on olemas skillis templates/github.

## Files Changed

- `lessons/0001-luba-on-frontmatter.html`: versioon 13 → 14.
- `lessons/0003-konteksti-eelarve.html`: versioon 20 → 21.
- `lessons/0009-load-ja-saladused.html`: versioon 16 → 17.
- `lessons/0022-tuhi-projekt-stack-ja-alus.html`: platvormimärge, versioon 13 → 14.
- `reference/ticket-plan.html`: mudelisildid, versioon 26 → 27.
- `vaade/`: genereeritud uuesti.

## Result

- Ülevaade: iga lessoni ja referentsi läbi filtreeritud AI-spetsiifiliste ridade kaudu (tools, model, failid, käsud, platvormi nimed). Silditud read olid enamasti juba korras. Parandati viis kohta, mis ei olnud silditud. Kogu teksti rida-realt ei ole loetud.
- Lessonid 0023, 0024 ja 0025 räägivad spec-kit'i käskudest ja failidest, mille platvorm on kaudselt Copilot. Need ei ole eraldi silditud.
- `check_course.py`: `PROBLEMS: 0`.

## Technical Details

- Lessonis 0006 (harjutus, jaotis 2) ja lessonis 0010 tehti muudatused eelmises sammus.

# 2026-12-26 - Claude ja Copilot sildid lessonites 0006 ja 0010

## Issues Fixed

1. **Lesson 0006 harjutuses olid Claude'i tööriistanimed ilma sildita.** Lõigus "Tööriistade piirang" oli Copilot'i reegel ilma Claude'i vasteta. Lahendus: harjutuses mõlemad variandid (Claude ja Copilot read) ja tabel kahe veeruga; lõigus sildid "Copilot:" ja "Claude:".
2. **Lesson 0010 triage-agendi tööriistad olid ilma sildita.** Lahendus: lisatud Copilot'i vaste (`read, search`).

## Files Changed

- `lessons/0006-rollid-ja-load.html`: sildid, mõlemad variandid, tabel, versioon 10 → 11.
- `lessons/0010-sisend-ja-oigused.html`: sildid, versioon 15 → 16.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

- Audit: otsisin kõigis lessonites AI-spetsiifilisi süntaksi ja märgiseid (tools, model, .claude/, .github/, CLAUDE.md, AGENTS.md, /fleet jm). Muu leitud oli juba sildistatud. Iga lessoni ei ole lõpuni läbi loetud.
- `check_course.py`: `PROBLEMS: 0`.

## Technical Details

- Vastavus: Claude `Read, Grep, Glob, Bash` ↔ Copilot `read, search, execute`; `Edit, Write` ↔ `edit`. Allikas: `reference/cross-tool-config-map.html`. Puudub = kõik tööriistad, tühi = ükski.

# 2026-12-26 - Lesson 0006: mudeli valik alamagendile

## Issues Fixed

1. **Alamagendi osas ei olnud öeldud, et mudelit saab valida ülesande järgi.** Kasutaja ettepanek: lisada, et alamagenti saab käivitada teise mudeliga, mis sobib tööle paremini või on odavam. Lahendus: lõik jaotises "2. Alamagent: mis see maksab" koos viitega jaotisele 4 ja ticket-plan näitega (ring 1 `haiku`, ring 2 `sonnet`, ring 3 `opus`).

## Files Changed

- `lessons/0006-rollid-ja-load.html`: uus lõik jaotises 2, versioon 9 → 10.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

- Lõik ütleb, et mudeli saab valida iga alamagendi jaoks, ja tõi näite, mis on kursuse skillis päriselt olemas.
- `check_course.py`: `PROBLEMS: 0`.

## Technical Details

- Lõik kirjeldab Claude agendi `model` võtit. Copilot poole vaikekäitumist ei ole selles lõigus kinnitatud, nagu jaotis 5 juba ütleb.
- Hindu lõigus ei ole. Ütleb ainult, et väiksem mudel on tavaliselt odavam.

# 2026-12-26 - Keis 0005: Pythoni failid ja kontekst CLAUDE.md eemaldatud

## Issues Fixed

1. **Keis 0005 oli Pythonis, kuigi kursuse stack on Java ja React.** Kasutaja otsus: Pythoni keisid kustutada. Lahendus: kustutatud kõik Python-failid `cases/0005/` all (`base_orders.py`, `fake_mailer.py`, `orders.py`, `test_*.py` kaustades `vibe`, `kontekst`, `specrun`, `spec`) ja `cases/0005/kontekst/CLAUDE.md`, mille käsk oli `pytest -q`.

## Files Changed

- Kustutatud: 15 faili. Kaustad `vibe/`, `specrun/` ja `kontekst/` tühjenesid ja eemaldati.
- `cases/0005/spec/spec.md` jäi alles.
- `vaade/cases/0005/`: genereeritud uuesti, kustutatud failide lehti ei jää alles.

## Result

- `cases/0005/` sisaldab nüüd `java/` (3 Maven-projekti, käivitamata), `react/` (3 Vitest-projekti, käivitatud) ja `spec/spec.md`.
- Lessonid ja referentsid ei viidanud kustutatud failidele. `check_course.py`: `PROBLEMS: 0`.

## Technical Details

- `spec/spec.md` kontrollirea "Kontroll: test_r1" viitab veel Pythoni testinimedele. Ei muudetud, otsus ootab.
- `cases/0005/java/kontekst/.project` ja `.settings/` on Eclipse/m2e IDE-failid. Ei kustutatud.

# 2026-12-26 - Keis 0005: pytest asendatud Vitest-väljunditega (osaline pilot)

## Issues Fixed

1. **Lessonis 0005 olid pytest-väljundid ja Python-keisid, kuigi kasutaja stack on Java ja React.** Kasutaja: testida tuleb Javat ja Reacti. Lahendus (osaline): lesson 0005 keisid 1 kuni 3 näitavad päris Vitest-väljundeid (`npm run test`), pytest on lessonist eemaldatud. Java-variant on olemas, aga väljundit lessonis ei ole, sest Maven ei käivitu siin.

## Files Changed

- `lessons/0005-kontrolltsukkel.html`: keisi 1 kuni 3 väljundid, "Miks see käsk", juhendi reegel, "Sinu katse", versioon 10 → 11.
- `cases/0005/react/{vibe,kontekst,spec}/`: uued Vitest-keisid (`package.json`, `orderService.ts`, `orderService.test.ts`), npm install.
- `cases/0005/java/{vibe,kontekst,spec}/`: uued Maven/JUnit 5 projektid (`pom.xml`, `src/`). Käivitamata.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

- React-variant käivitatud, kõik roheline või punane nii, nagu lesson näitab: keis 1 `1 passed`; keis 2 enne parandust `1 failed | 1 passed`, pärast `2 passed`; keis 3 enne parandust `2 failed | 1 passed`, pärast `3 passed`.
- Java-variant käivitamata. Maveni seadistus suunab päringud mirror'ile `patton.estpak.ee`, mis selles masinas ei lahene. Ajutine otse-Central seadistus blokeeriti.
- Python-keisid (`cases/0005/*.py`) ja `cases/0005/kontekst/CLAUDE.md` (käsk `pytest -q`) jäid alles.

## Technical Details

- Väljundid on päris, Vitest-i ajatempel ja `RUN` rida on eemaldatud.
- React-testid kontrollivad tühistamise loogikat (`orderService.ts`), mitte komponendi renderdamist.
- Java ja React kontrollivad samu nõudeid: R1 staatus ja üks e-kiri, R2 teine tühistamine ei saada e-kirja, R3 saadetud tellimust ei tühistata.

# 2026-12-26 - Pytest selgitus lessonis 0005

## Issues Fixed

1. **Keisi 2 pytest-väljund oli segane ja pytest tundus kursuse stackiga mitte seonduv.** Kasutaja küsimus: mida pytest testib ja miks see on, kui stack on Java ja React. Lahendus: lessonis 0005 keisi 2 juures selgitus, kuidas väljundit lugeda (FAILED, assert, kokkuvõte) ja märge, et pytest on Pythoni näide. Sinu stacki vaste on `./mvnw -q verify` (Java) ja `npm run test` (React).

## Files Changed

- `lessons/0005-kontrolltsukkel.html`: "Kuidas seda väljundit lugeda" ja "Miks pytest" keisi 2 juures, versioon 9 → 10.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

- Keis 2 on arusaadav ilma Python-teadmiseta. Pytest jäi alles, sest 9 lessonit ja 13 casefaili kasutavad seda.
- Eemaldamist ei tehtud, see on kasutaja otsus. Ülejäänud 8 lessonit on veel ilma selgituseta.

## Technical Details

- Keiside kood (`cases/0005/kontekst/`) on Pythonis. Ümberkirjutamine JUnit või Vitest peale nõuaks kõigi keiside ja väljundite muutmist.

# 2026-12-26 - Stiilireeglid: rea max 140, builder ja parameetrite piirid

## Issues Fixed

1. **Stiilireeglite numbrid ei vastanud kasutaja otsusele.** Kasutaja täpsustas: rea max on 140 (mitte 134), builder alates 4 parameetrist (mitte üle 5), iga parameeter eraldi reale alates 3 parameetrist (mitte alates 4). Lahendus: `coding.md` ja `AGENTS.md` jaotises "Stiil ja vorming" uued piirid, näide 3 parameetriga.

## Files Changed

- `templates/claude/rules/coding.md`: rea max 140, eraldi read üle 2 parameetri, builder üle 3 parameetri, näide, versioon 1.2 → 1.3.
- `templates/AGENTS.md`: sama, versioon 1.2 → 1.3.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

- Piirid vastavad kasutaja otsusele. Reviewer viitab samale jaotisele, seega kontroll muutus automaatselt.
- Varasemad kirjed (2026-12-26 "Stiil ja vorming" ja "Meetodi parameetrite reegel") kirjeldavad vana piiri. Neid ei muudetud. Kehtiv on see kirje.

## Technical Details

- Soft limit 120 jäi samaks. Max 140 on kõva piir, üle selle on leid.
- Builder: "enam kui 3 parameetrit", sest kasutaja märkis, et allkiri läheb muidu pikaks.

# 2026-12-26 - Meetodi parameetrite reegel stiili jaotises

## Issues Fixed

1. **Stiilireeglites puudus meetodi parameetrite paigutus.** Kasutaja nõue: meetodil üle 3 parameetri, iga parameeter eraldi real alates esimesest. Kui parameetreid on palju, kaalu builderit või parameetriobjekti (`record`). Lahendus: kaks reeglit ja Java-näide jaotises "Stiil ja vorming" arendusreeglites (`templates/claude/rules/coding.md`) ja GitHub-variandis (`templates/AGENTS.md`).

## Files Changed

- `templates/claude/rules/coding.md`: kaks reeglit, näide, versioon 1.1 → 1.2.
- `templates/AGENTS.md`: sama, versioon 1.1 → 1.2.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

- Reviewer kontrollib seda automaatselt, sest punkt 4 viitab jaotisele "Stiil ja vorming" ja vormingu kategooria hõlmab parameetrite paigutust.
- Reviewer'i enda juhend ei muutunud, versioonid jäid samaks.

## Technical Details

- "Üle 3" järgib kasutaja sõnastust ("enam kui 3"), st neljas ja edasi.
- Builderi soovituse piir (üle 5) on minu valik, kasutaja ei määranud arvu. Muuda vajadusel.
- Näide on Java; kui projekt ei ole Java, asenda see jaotis.

# 2026-12-26 - Stiil ja vorming reeglites, reviewer kontrollib neid

## Issues Fixed

1. **Reviewer'il ei olnud kirjeldatud stiili, mida kontrollida.** Lahendus: jaotis "Stiil ja vorming" arendusreeglites (`templates/claude/rules/coding.md`) ja GitHub-variandis (`templates/AGENTS.md`). Sisu: koodi stiil ja parimad tavad (Java 16+ `record` andmete kandjatel, JPA `@Entity` jääb klassiks, `jakarta.*` importid, vigu ei neelata, nimetused, tärnimpordid, kommentaarid) ning vorming (rea pikkus 120 soovitus, üle 134 on leid, üks avaldus rea kohta).

## Files Changed

- `templates/claude/rules/coding.md`: jaotis "Stiil ja vorming", versioon 1.0 → 1.1.
- `templates/AGENTS.md`: sama jaotis, versioon 1.0 → 1.1.
- `templates/claude/agents/reviewer.md`: punkt 4 viitab `.claude/rules/coding.md` jaotisele, versioon 1.2 → 1.3.
- `templates/github/agents/reviewer.agent.md`: punkt 4 viitab AGENTS.md jaotisele, versioon 1.3 → 1.4.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

- Reviewer'i stiilikontroll on kirjeldatud ja viitab ühele allikale igas platvormis. Reeglid on samad, mis arendaja järgib.
- Reviewer ei käivita lintrit ise (tööriistad: Read, Grep, Glob). Rea pikkust ja vormingut kontrollib diffi lugemisega, lint-väljund tuleb verify-sisendist.
- Cases-kaust jäi muutmata, need on näidised.

## Technical Details

- Otsus: 120 on soovitus, 134 on kõvem piir. Kasutaja täpsustus: 120 võib vabamalt ületada, 14 märki on ok.
- Java-näide. Stack-malli keel on Java 25 LTS, seega `record` on saadaval. Jaotis tuleb asendada, kui projekt ei ole Java.
- Reeglid on kahes kohas, sest Claude ja Copilot loevad erinevaid faile. Sisu peab mõlemas olema sama.

# 2026-12-26 - Reviewer kontrollib stiili

## Issues Fixed

1. **Reviewer ei kontrollinud stiili.** Mall keelas: "Ära otsi stiili ega sobimatuid probleeme". Kasutaja nõue: stiil on oluline ja peab olema vaadatud. Lahendus: punkt 4 kontrollib diffi projekti stiilireeglite vastu (lint- ja vormindusreeglid jaotisest "Käsud" ning jaotis "Reeglid"). Reeglis kirjas stiilirikkumine on leid (`Viga: kood`) ja blokeerib APPROVE. Reeglid katmata stiil on märkus ja ei blokeeri.

## Files Changed

- `templates/claude/agents/reviewer.md`: punkt 4, sisend (lisatud stiilireeglid), versioon 1.1 → 1.2.
- `templates/github/agents/reviewer.agent.md`: sama, viide AGENTS.md-le, versioon 1.2 → 1.3.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

- Reviewer vaatab stiili, aga lintrit ise ei käivita (tööriistad: Read, Grep, Glob). Lint-väljund tuleb verify-sisendist, reviewer võrdleb diffi reeglitega.
- Cases (`cases/*/agents/reviewer.md`) jäid muutmata, need on näidised.

## Technical Details

- Stiilireeglid on ainult CLAUDE.md või AGENTS.md "Reeglid" ja "Käsud" jaotistes. Kui projektil neid pole, ei ole reviewer'il stiilinormi, millega võrrelda. Seetõttu on õige ka lisada need projekti täitmisel.

# 2026-12-26 - Kontrollisilmus asendatud sõnaga "kontrolltsükkel"

## Issues Fixed

1. **Sõna "kontrollisilmus" ei ole eestikeelne.** Kasutaja märkus. Lahendus: "kontrolltsükkel" (control loop). estnltk `check_compound_familiarity` tunnistas sõna lubatuks (`attested`, `in_crawl`). Lessoni failinimi `0005-kontrollisilmus.html` muudeti `0005-kontrolltsukkel.html`, sest kõik lessonite failinimed on ASCII.

## Files Changed

- `lessons/0005-kontrollisilmus.html` → `lessons/0005-kontrolltsukkel.html`: pealkiri, versioon 8 → 9.
- `index.html`, `assets/nav.js`: lingid ja navigatsioonisilt.
- `lessons/0004-plaan-enne-koodi.html` (14 → 15), `0017-kontekst-tuhi-projekt.html` (11 → 12), `0018-kontekst-suur-migratsioon.html` (9 → 10, kuupäev 2026-12-25 → 2026-12-26), `0019-spec-enne-koodi.html` (8 → 9): lingid ja tekst.
- `reference/arendusvoog.html` (3 → 4), `reference/verification-checklist.html` (1 → 2): lingid.
- `tasks/todo.md`: kirje.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

- Sõna ei esine enam lessonites, referentsides, navigatsioonis ega indeksis. `check_course.py`: `PROBLEMS: 0`.
- Jäeti ajalooline: vana HISTORY kirje (2026-12-26, "Plaani pealkirjad") ja mõned varasemad kirjed mainivad vana failinime.

## Technical Details

- Failinime transliteratsioon `ü` → `u` (`kontrolltsukkel`), et URL oleks ASCII nagu teistel lessonitel.

# 2026-12-26 - Plaani pealkirjad inglise vastetega

## Issues Fixed

1. **Plaanimallide pealkirjad olid ainult eesti keeles.** Kasutaja nõue: "Mis ei sisaldu" ja "Kinnitus" peavad olema sulgudes inglise vastega. Lahendus: "## Mis ei sisaldu (Not included)" ja "## Kinnitus (Confirmation)" plaanimallides ja lesson 0004 näidises. `cases/0004/plan_check.py` otsib pealkirja eesliidet (`startswith`), seega kontroll ei katkenud.

## Files Changed

- `templates/docs/plans/_template.md`, `_naide-bugi-plaan.md`, `_naide-plaan.md`: pealkirjad inglise vastetega.
- `lessons/0004-plaan-enne-koodi.html`: näidisplaani pealkirjad `<pre>` plokis, versioon 13 → 14.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`, 293 md-faili). Skript kirjutas kõik HTML-id uuesti. Millised failid sisult muutusid, ei kontrollitud, sest git-baasi ei ole.

## Result

- `python3 tools/check_course.py`: `PROBLEMS: 0`.
- Jäi eestikeelseks (otsus ootab): `cases/0004` ja `cases/0027` plaanid, `templates/docs/specs/*`, lessonid 0005, 0007, 0009, 0017, 0020, 0027 ja referentsid.

## Technical Details

- Pealkirja muutus ei muuda kontrolli: `plan_check.py` otsib eesliidet `## Mis ei sisaldu`.
- Plaanimalli rida `Versioon: 1` on plaani enda väli. Malli enda versiooni rida puudub, see on eelnev lünk ja jäeti praegu puutumata.

# 2026-12-26 - Pealkiri "Mittesisaldub" asendatud sõnaga "Mis ei sisaldu"

## Issues Fixed

1. **Pealkiri "Mittesisaldub" ei ole eestikeelne sõna.** `estnltk` spell_check märgib sõna vigaseks (soovitus "Mittesisalduv") ja morfoloogia analüüs loeb seda pärisnimeks. Lahendus: pealkiri on "Mis ei sisaldu" kõigis plaani- ja spec-mallides, mallinäidetes, case 0004 plaanides, lessonites 0004, 0017, 0020, 0027 ja `cases/0004/plan_check.py` kontrollis. Lessonis 0027 lowercase liitsõna "mittesisaldub-loend" asendatud fraasiga "loendisse „mis ei sisaldu“".

## Files Changed

- `templates/docs/plans/_template.md`, `_naide-bugi-plaan.md`, `templates/docs/specs/_template.md`, `_naide-paeviku-otsing.md`: pealkiri.
- `cases/0004/plan_check.py`, `cases/0004/kontekst/plan.md`, `cases/0004/spec/plan.md`: pealkiri ja kontrolli rida.
- `lessons/0004-plaan-enne-koodi.html`, `0017-kontekst-tuhi-projekt.html`, `0020-spec-kirjutamine.html`, `0027-pilet-plaaniks.html`: tekst, versioon +1, kuupäev 2026-12-26.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`). Muutusid ainult need seitse faili, mis pealkirja sisaldavad.
- `HISTORY.md`: see kirje.

## Result

`python3 tools/check_course.py` annab `PROBLEMS: 0`. `cases/0004/plan_check.py` annab `OK: 5 sammu, igal verify` mõlemale case 0004 plaanile.

## Technical Details

- Mallidel `templates/docs/plans/_template.md` ja `templates/docs/specs/_template.md` ei ole oma versioonimarkerit; "Versioon: 1" on plaani või spec-i väli. Seetõttu malli versiooni ei tõstetud.
- `vaade/` ei muutu käsitsi: pärast md-muudatust käivita `.venv/bin/python tools/md_vaade.py`.

# 2026-12-26 - Copilot näite ehitus ja test eraldi ridadel

## Issues Fixed

1. **Copilot näites olid ehituse ja testi käsud ühel real.** Lessoni 0003 näites "Ehita: ./gradlew build. Testi: ./gradlew test. Enne ..." olid kõik käsud ja samm ühes lõigus, nii et käsud ei paistnud silma. Lahendus: "Ehita:", "Testi:" ja "Enne muudatuse lõpetamist" on eraldi ridadel. Sama jaotus nagu CLAUDE.md näites, kus käsud on eraldi ridadel.

## Files Changed

- `lessons/0003-konteksti-eelarve.html`: Copilot näite käsud eraldi ridadele; versioon 19 -> 20, kuupäev 2026-12-26.
- `HISTORY.md`: see kirje.
- `vaade/HISTORY.html`: genereeritud uuesti (`tools/md_vaade.py`).

## Result

`python3 tools/check_course.py` annab `PROBLEMS: 0`, nagu enne muudatust.

# 2026-12-26 - Vibe coding ainult lessonis 0005, teistes kontekst ja spec

## Issues Fixed

1. **Vibe coding keis oli kõigis lessonites.** Kasutaja nõue: vibe coding peab olema ainult ühes lessonis, teistes kaks varianti (kontekstipõhine ja spec-driven), mõlemad lessoni sisuga. Põhjus: 25. detsembri punkt 28 lisas vibe keisi kõigisse lessonitesse. Lahendus: vibe keis jäi lessonisse 0005 (pytest, topeltkiri, R3 auk). Lessonites 0001 kuni 0004 ja 0006 kuni 0028 on harjutuses Variant 1 (kontekstipõhine) ja Variant 2 (spec-driven).
2. **Vibe-sildid kaustanimedes ja failinimedes.** 0011 `vibe` -> `kasitsi`, 0019 `prompt_vibe.txt` -> `prompt_ebamaarane.txt`, 0022 `vibe` -> `tuhi`, 0028 `vibe_otsus.txt` -> `otsus_halb.txt`.
3. **Kirjutatud väljundid ei vastanud skriptidele.** 0022 Variant 1 viitas stack-failile, mida kaustas ei ole. 0022 Variant 2 kirjutas kontrolli väljundisse stack- ja ADR-rea, mida skript ei trüki. 0024 Variant 1 ütles, et kontroll loeb overrides-faili, aga `check.sh` loeb SKILL.md-d. 0026 kirjutas "Moodul X", andmetes on "Moduul X". Lahendus: iga väljund käivitati päris kaustas ja tekst viidi kooskõlla.

4. **Privaatsed viited lessonites 0006 ja 0011.** Lessonid viitasid autori repole (`.claude/roster`, `scripts/sync-agent-team.py`, `docs/agent-team.md`), mida kursuses ei ole. Lahendus: viited asendatud kursuse mallidega (`templates/claude/agents/`, `templates/github/agents/`), 0011 näitekontroll on `cases/0011/drift_check.sh`.
5. **Lesson 0001 punkt 1 oli ajalugu, mitte õpetus.** Punkt kirjeldas ühe repo juhtumit ja ei seostunud õppetunni mehhanismiga. Lahendus: punkt on nüüd "Kaks kihti: frontmatter ja keha", näitab kahte samasugust agenti erineva tööriistade reaga ja päris `check_tools.py` väljundit.
6. **Lesson 0001: punktid 2 ja 4 olid autori repo ja ei õpetanud.** Punkt 2 kirjeldas skripti teisendust ja punkt 4 repo arvusid (20/20, 0/11) ja kontrollkäsku, mille õppija ei vaja. Lahendus: punkt 2 on tabel Claude ja Copilot tööriistanimedest ilma skriptita; punkt 4 on asendatud sektsiooniga "Miks tööriistu piirata" (roll määrab tööriistad, tekst on palve, load täiendavad); lisatud sektsioon "Kolm lähenemist ja tööriistad" (vibe, kontekst, spec-driven) viitega `reference/arendusviisid.html`-le.
7. **Skriptinimed lessonites olid lahti kirjutamata.** Õppija pidi kopeerima `check_tools.py` või `drift_check.sh` ilma, et saaks faili avada. Lahendus: lessonite proosas olevad `.py` ja `.sh` nimed on lingitud failile `cases/` all (`cases/NNNN/...`, lessoni oma kaustast). Koodiplokid ei muutunud. Lingitud 20 lessonis, versioonid +1, kuupäev 2026-12-26.
8. **Privaatsed viited lessonites 0002, 0023 ja referentsides.** Lehed viitasid autori repole ("minu repo", "meie skript", `scripts/sync-agent-team.py`, `.claude/roster`, "kohalik allikas"). Lahendus: viited asendatud kursuse mallidega (`templates/claude/agents/`, `templates/github/agents/`) või neutraalse märkega "kohalik kontroll, 2026-12-23". Lehed: `RESOURCES.md`, glossary, sync-checklist, cross-tool-config-map, permissions, instruction-layers, lessons 0002 ja 0023. `vaade/` genereeritud uuesti.
9. **Genereeritud failid lessonites ilma näiteta.** Lessonid 0014, 0021 ja 0024 viitasid `init.sh` ja `create-new-feature.sh`, mida kursuses ei olnud. Lahendus: `cases/genereeritud/` kaust. README selgitab, miks sisu ei ole igas repos sama (generaatori versioon, agent, repo seis, presetid ja overrides). Näited (`create-new-feature.sh`, `harness/init.sh`) on käivitatud scratch-koopias. Lessonites on märge ja link.
10. **Lesson 0023 baasrepo ei vastanud tekstile.** Tekst kirjeldas nelja faili (README, `src/orders.py`, `docs/notes.md`, `.github/copilot-instructions.md`), aga kaustas oli `calc.py` (`add(a, b)`), mida ükski teine lesson ei kasutanud. Lahendus: `calc.py` ja `tests/` eemaldatud, loodud neli faili. Konstitutsiooni näide viitab nüüd `src/orders.py` funktsioonile `list_orders`. Lessoni viited `calc.py`-le asendatud.
11. **"Meie repo" sõnastus lessonites 0004, 0009 ja 0010.** Autori repo viide asendatud: "Kursuse repos", "Näitereegel", "kursuse mall", "sinu repos". Versioonid +1.
12. **Baasrepol puudus test.** Lisatud `tests/test_orders.py` (admin, kasutaja, staatusfilter). Lesson 0023 loetelu: viis faili. Test käivitatud koopias: 3 passed.
13. **Lesson 0001 tabeli lahter ja päis.** Kontekstipõhise lahter oli kokku surutud ("frontmatteris, kontrolli verify-käsk ja reviewer"). Lahendus: lahter kirjutatud lahti (agendifaili päis, tööriistade rida, verify-käsk, reviewer). Päis: "Viis" -> "Lähenemine", "Tööriistade piir" -> "Kuidas tööriistu piiratakse". Versioon 11.
14. **Lesson 0002: sõna "pind".** Tõlge inglise "surface" sõnast, lessonis ebaselge. Lahendus: "keskkond" (pinnad -> keskkonnad, pinna tabel -> keskkondade tabel, tabeli päis "Keskkond"). Lause "Reegel, mis on vales failis" -> "Reegel, mis on valesti paigutatud". Ka "Millises pinnas" -> "Millises keskkonnas" ja "Pinnade tabel" -> "Keskkondade tabel". Versioon +1. Jäi alles: referentsilehe pealkiri "Copilot: mis pind loeb mida" (`reference/instruction-layers.html`) ja ankur `#copilot-pinnad`, mida lesson 0002 linkib.
15. **Sõna "pind" teistes lehtedes.** Sama tõlkesõna ("surface") oli referentsidel `instruction-layers`, `model-criteria`, `glossary` ja `cross-tool-config-map`. Asendatud "keskkonnaga". Anchor `#copilot-pinnad` -> `#copilot-keskkonnad` (lesson 0002 link uuendatud). "Pinned" lessonis 0024 jäi, see on inglise sõna version pinning jaoks.
16. **Lesson 0002 oli segane ja kirjeldas veebipindu.** Lessonis olid GitHub.com Chat, cloud agent, VS Code ja muud veebi- ja IDE-pinnad, sõna "juhend" ja "kiht" ei olnud selgitatud. Lahendus: lisatud definitsioonid (juhend, kiht); tabel ainult Claude Code ja Copilot CLI kohta (kasutaja, repo, osa failidest, agendi juhend); järjekorra jaotis ainult Copilot CLI kohta; viktoriini 1 küsimus CLI-põhine (path-specific fail). Harjutus ja kontroll jäid samaks. Versioon 12.
17. **Referentsi juhendite kihid: veebi- ja IDE-read.** Kasutaja: VS Code võib jääda, sest osa kasutajaid töötab VS Code sees. Eemaldatud GitHub.com Chat, cloud agent, code review, VS Code cloud agent, Visual Studio, JetBrains, Eclipse ja Xcode read ning järjekorra rida "GitHub.com Chat". Jäävad VS Code Chat ja Copilot CLI. Versioon 5.
18. **Referentsi IDE-read.** Kasutaja: VS Code, Visual Studio või JetBrains võivad jääda, sest osa kasutajaid töötab IDE sees. Taastatud Visual Studio Chat ja JetBrains Chat. Eclipse ja Xcode on endiselt eemaldatud. Versioon 6.
19. **Referentsi juhendite kihid: kõik read tagasi.** Kasutaja: kõik võivad olla tabelis, et oleks kõik olemas. Taastatud GitHub.com Copilot Chat, cloud agent, code review, VS Code cloud agent, Eclipse, Xcode ja järjekorra rida "GitHub.com Chat". Visual Studio, JetBrains ja VS Code Chat jäävad. Versioon 7.
20. **Lesson 0002: `.claude/rules/coding.md` polnud kursuses ja linki ei olnud.** Fail oli kohalikust kontrollist, mitte kursuse failis. Lahendus: lisatud kursuse näidis `templates/claude/rules/coding.md` (versioon 1.0), vaade genereeritud, link lessonis 0002 ja referentsis `instruction-layers`. Lessonis 0002 versioon 13, referentsis versioon 8.
21. **Failiviited lingiti.** Lessonites 0002, 0003, 0004, 0009, 0010, 0014, 0015, 0016, 0017, 0021 ja 0022-0024, 0027 ning referentsides `katsetused`, `long-task-harness`, `ticket-plan` viited (CLAUDE.md, AGENTS.md, copilot-instructions.md, reeglid.txt, api.instructions.md jt) lingitud kursuse failidele (vaade, cases, genereeritud). Lingitud ei ole kasutaja- ja tööriistafailid (`~/...`, `.claude/...`, GEMINI.md, MEMORY.md, REVIEW.md), mustrid (`*.md`, `NIMI`) ega üldnimed (`plan.md`, `spec.md`, `tasks.md`), sest kursuses pole neile ühest faili. Versioonid +1.
22. **Skriptid ilma vaate ja lingita.** Käskudes (`$ python3 kiht_check.py .`) ja proosas lingiti skriptid toorfailile, mis brauseris võib alla laadida, ega kuvanud koodi. Lahendus: `tools/md_vaade.py` genereerib ka `cases/**/*.py` ja `cases/**/*.sh` vaated (`vaade/cases/...html`, koodiplokk, tagasi toorfaili link). Lessonite ja referentsite lingid suunatud vaatele ja `<pre>` käskudes lingitud skriptinimed (52 kohta). Kontrollitud: kõik lingitud vaated on olemas, `kiht_check.py` kontekst-kausta väljund ühtib lessoniga. `check_course.py`: PROBLEMS 0.
23. **Case-failide toorlingid andsid valge lehe.** Lingid `cases/` md-, txt- ja json-failidele viisid toorfailile, mida brauser ei kuva. `tools/md_vaade.py` genereerib nüüd `cases/**/*.md` samas kujunduses kui teised md-failid, ning `cases/**/*.txt` ja `cases/**/*.json` koodivaatena. Kõik lessonite ja referentsite toorlingid (35 kohta, 12 faili) suunatud vaatele. Kontrollitud: `api.instructions.html` kuvab sisu, kõik lingitud vaated on olemas. `check_course.py`: PROBLEMS 0.
24. **Path-specific reegel: seletus ja näited.** Lesson 0003 rida "Ainult osa koodist" selgitab nüüd, mida see tähendab (mustrile vastavad failid, laetakse ainult siis, kui töö neid puudutab), ja sisaldab Claude näidet (`paths`, nagu `cases/0003/kontekst/.claude/rules/web.md`). Lesson 0002 case-fail `api.instructions.md` (kontekst ja spec) sai päise `applyTo: "api/**"`, sest ilma selleta ei olnud reegel path-specific. Kiht-kontroll ei kontrolli päist, väljund jäi samaks. Versioon 0003 +1.
25. **Lesson 0002 harjutus: path-specific seletus.** Sama seletus, mis lessonis 0003 (applyTo, paths, muster `api/**`, kehtib API koodile). Versioon +1.
26. **Lesson 0003: `@docs/stack.md` seletus.** Rida oli näites ilma selgituseta. Lisatud lõik pärast koodiplokki: import, suhteline tee, kuni neli sammu, kulu ei vähene, korrastuse eelis, stacki mall. Versioon +1.
27. **Lesson 0003: `docs/stack.md` ilma lingita.** Seletuses mainiti faili, aga viidet ega vaadet ei olnud. Lisatud link täidetud näitele (`cases/0022/spec/stack.md`) ja mallile (`templates/docs/stack/_template.md`), ka näiteploki reale `@docs/stack.md`. Versioon +1.
28. **Lesson 0003: stack dubleeris ja näite viide oli teises projektis.** CLAUDE.md näidises oli stack otse esimeses reas ja samal ajal imporditi `docs/stack.md`, mis hoiab sama infot. Lahendus: stack eemaldati näidisest (jääb viide failile), lisatud kursuse näide `cases/0003/docs/stack.md` (Veebipood, Spring Boot 3, Java 21, PostgreSQL 16, React 18) ja lingid suunati sellele. Versioon 15.
29. **Stack näite read ühinesid.** `cases/0003/docs/stack.md` kirjutati loeteluks, sest markdown ühendab ilma tühja reata read üheks lõiguks. Vaates on iga rida nüüd eraldi.
30. **Stack näide sisaldas käsku.** `cases/0003/docs/stack.md` viide `./gradlew check` dubleeris CLAUDE.md näite käsud. Lahendus: käsk eemaldatud, stack-fail hoiab ainult tehnoloogiavalikuid. Avatud: stacki mall (`templates/docs/stack/_template.md`) sisaldab Verify-tabelit, mis on sama vastuolu. Otsus kasutajale.
31. **Lesson 0003: näidete keel.** Lisatud lause: näited on eesti keeles (õppematerjal), päisevõtmed ja käsud inglise keeles, projektifailide keel on tiimi valik. Versioon +1.
32. **Märkused: auto mode, täpsus, MCP.** Lesson 0009: auto mode ja allow/deny reeglid (allikas: Claude Code permission modes, 2026-12-26). Lesson 0004: täpsed juhised ja eelistused (allikas: Claude Code best practices, 2026-12-26). Lesson 0010: MCP, ainult autori kogemus, ametlikku allikat ei lisatud. Boris Cherny väited (artiklist, sekundaarne allikas) lessonitesse ei läinud: allikad on vastuolus (95% Projects vs Claude Code, tippide arv). Versioonid: 0004 12, 0009 14, 0010 14.
33. **Artikli (Marina Wyss) väited kinnitati Anthropicu allikatest ja lisati märkustena.** Lesson 0003: otsing ja context rot (essee 2025-09-29), vahemälu järjekord ja süsteemiprompti muutus (platform ja Claude Code docs, 2026-12-26). Lesson 0005: agendi enesehindamine (harness-design 2026-03-24). Lesson 0007: iga mudel oma vahemälu, mudeli vahetus keset vestlust (Claude Code docs). Lesson 0009: 93% kinnitusi (auto mode 2026-03-25), approval fatigue, 84% sisemine arv, failisüsteemi ja võrgu piir (sandbox 2025-10-20). Lesson 0014: harness mõiste kursuses ja Anthropicu terminikasutus (effective harnesses 2025-11-26, ei anna definitsiooni). Ei lisatud: mälu kui ennustus (tsitaat kontrollimata), Pokémon ja Opus 5 arvud (kontrollimata), tööriistade arv (ei olnud nimekirjas). Versioonid: 0003 17, 0005 6, 0007 10, 0009 15, 0014 11.
34. **Lesson 0010: kolmanda osapoole oskused ja laiendused.** Lisatud märkus: vaata allikat, lubasid ja toimingut enne paigaldamist. Viide lessonile 0021 (spec-kit README: kataloogi kirjed ei ole auditid). Tööriistade nimekirja ei lisatud, sest see vananeb ja allikad on kontrollimata. Versioon +1.
35. **Pika töö üldised soovitused (Anthropic, 2026-03-23).** Lisatud üldised märkused: lesson 0014 ebaõnnestunud katsed on olek; lesson 0005 valmisolekut mõõda, ära küsi; lesson 0016 järjest või paralleelselt. Ei lisatud konkreetseid tehnikaid, väljaid ega arve (0,1%, 2000 sessiooni, Ralph loop, Python- ja bash-näited), sest neid ei ole kursuses käivitatud. Versioonid: 0014, 0005, 0016 +1.
36. **Üldised märkused: rõhutus, automaatne kontroll, keeld ja vanad reeglid.** Lesson 0003: rõhutus paneb reegli üle rakendama (best practices, 2026-12-26). Lesson 0005: automaatne kontroll enne lõpetamist, väljumiskoodi tähendus, silmuse kaitse (hooks, 2026-12-26). Lesson 0009: keeld enne luba, käsu tekstireeglid ei ole turvapiir, /permissions ülevaade (permissions, 2026-12-26). Ei lisatud artikli arve, konkreetseid käske ega näiteid (/doctor prompt-audit, /sandbox, REVIEW.md, 50 vooru, Read(.env) lühikuju), sest need pole kinnitatud. Versioonid: 0003, 0005, 0009 +1.
37. **Lesson 0003: stacki lõigu viited.** Esimene `@docs/stack.md` ja mitu muud mainimist olid lingita. Kõik `docs/stack.md`, `@docs/stack.md`, `CLAUDE.md` ja malli nimed lõigus suunavad nüüd vaatele (näide `vaade/cases/0003/docs/stack.html`, mall `vaade/templates/docs/stack/_template.html`, CLAUDE `vaade/templates/CLAUDE.html`). Versioon +1.
## Files Changed

- `lessons/0001` kuni `lessons/0028`: harjutuse jaotis, kaks varianti (0005 kolm keist: vibe, kontekst, spec). Versioonid tõstetud.
- `lessons/0011`, `0019`, `0028`: sildid ümber nimetatud, versioon +1.
- `lessons/0022`, `0024`: harjutus ümber kirjutatud väljunditega, mis tulid päris käivitusest, versioon +1.
- `lessons/0026`: "Moduul X", versioon +1.
- `lessons/0001`: punktid 1 ja 2 ümber kirjutatud, punkt 4 asendatud sektsioonidega 4 ja 5, versioon 10. `lessons/0006`: versioon 8. `lessons/0011`: versioon 7.
- `cases/`: uus kaust, 233 faili, kõik 0005-0028 näitekaustad (ilma `.git` ja cache-failideta), `cases/README.md`.
- `cases/genereeritud/`: uus, README ja näited (`spec-kit/.specify/feature.json`, `spec-kit/.specify/init-options.json`, `spec-kit/create-new-feature.sh`, `harness/init.sh`).
- `lessons/0002`, `0014`, `0021`, `0023`, `0024`; `reference/glossary`, `sync-checklist`, `cross-tool-config-map`, `permissions`, `instruction-layers`; `RESOURCES.md`: privaatsed viited asendatud, versioonid +1. `vaade/`: genereeritud uuesti.
- `cases/`: juurest eemaldatud neli identset koopiat (`kit_check.py`, `faas_check.py`, `otsus_check.py`, `viide_check.py`) ja vana `plan_check_ticket.py`. Lessonid viitavad lessoni kausta failidele.
- `HISTORY.md`, `tasks/todo.md`: uuendatud.

## Result

- `check_course.py`: PROBLEMS 0.
- Vibe coding on keisina ainult lessonis 0005. Sõna "vibe" esineb veel lessonis 0028 võrdlustabelis (kolm lähenemist kõrvuti), mitte harjutuse keisina.
- Kõik 0022 kuni 0028 väljundid käivitati päris case-kaustadel ja kontrolliti.

## Technical Details

- Case-kaustad on nüüd kursuse repos kaustas `cases/` (scratchpadis on sama koopia). Git-kaustades `.git` puudub, seega `git init` enne käivitamist (vt `cases/README.md`).
- Lahendatud: kõik privaatsed viited lessonites ja referentsides; 0023 baasrepo vastab lesson tekstile; "meie repo" lessonites 0004, 0009, 0010. Jäi alles: "Meie sõnas" lessonites 0001 ja 0014 (autori hääl, mitte failiviide).

# 2026-12-25 - md-failid lingitud, näiteskill naide

**Kuupäev:** 2026-12-25

## Issues Fixed

1. **Ticket-plan: docs/stack.md ja spec-mall linkimata.** Lehel mainiti `docs/stack.md` ja spec-faili ilma lingita mallile, jaotis 13 ei loetlenud stack- ega spec-malli. Lisatud lingid sammudele 7, jaotistele 12 ja 13 ning näidetele.
2. **Kursuse md-failid mainiti ilma lingita.** CLAUDE.md, AGENTS.md, copilot-instructions.md, HISTORY.md, RESOURCES.md, docs/stack.md, docs/specs/ ja docs/tickets/ failid linkitud nende vaatele. Lisatud 47 linki 21 lehel.
3. **Arendusvoog: spec-faili asukoht vale.** Oli `docs/plans/<ülesanne>.md`, nüüd `docs/specs/<funktsioon>.md`, lingitud.
5. **Nummerdatud ja punktiloendid renderdusid ühe lõiguna.** Markdown-vaade ei alusta listi lõigu sees ilma tühja reata. Näiteks ticket-plan skillis "Voo järjekord" oli üks pikk rida. Lisatud tühi rida 23 kohta 13 mallifailis, sh naide-skilli eelmises versioonis.
4. **Üldine SKILL.md mainimine ilma näiteta.** Lisatud näiteskill `templates/claude/skills/naide/SKILL.md` ja `templates/github/skills/naide/SKILL.md`. Üldised SKILL.md mainimised lingivad Claude näitele. Rida `/ticket-plan` lingib ticket-plan skillile.

6. **Ticket-plan: ülevaate tsükkel puudus.** Sammus 9 kirjutati reviewer otsus, aga CHANGES REQUESTED järel ei olnud reegli, mis viib tagasi arendusse. Lisatud ülevaate ring: parandussammud plaani, tagasi sammu 6, max 3 ringi: ring 1 haiku, ring 2 sonnet, ring 3 opus. Ülevaate samm ei lähe sammude arvusse. Kommentaari vastused lähevad spec-i eeldustesse. Leht ütles "skill ei käivita agente", skill käivitab reviewerit. Lehe jaotis 9 parandatud.
7. **Vaate md-failid: mallinimed lingita.** `docs/stack.md` ja projektiteed (pilet, spec, plaan) ei olnud vaates lingitud. `tools/md_vaade.py` lingib nüüd need mallidele, samuti md-nimed tavatekstis. Mallifailides eelistab lingi sihtkoht malli kausta (HISTORY.md -> templates/HISTORY.md).
8. **Ticket-plan lehe käivitamine.** Claude Code ja Copilot olid kaks nummerdatud sammu, nüüd on need sammu 1 alamvariandid (a, b).
9. **Variandid nummerdatud listis.** Kahe variandi sammud olid eraldi nummerdatud punktidena või ühes punktis. Nüüd on need sammu alamvariandid (a, b): `lessons/0027` (3. Käivitamine) ja `reference/sisseviimine` (11. Tagasivõtmine).
10. **Pilet võib olla .txt fail.** Skill ja ticket-plan leht lubavad pileti faili `docs/tickets/<PILET>.txt` sama struktuuriga kui `.md`. Sama lessonis 0027.
11. **Plaanivälised muudatused ja planeerimise mudel.** Väike plaanivälise faili muudatus on lubatud, kui see ei lisa uut faili ega muuda AC-d, ja kirjutatakse plaani jaotisse `Plaanivälised muudatused`. Plaani kirjutab alamagent `analyst` mudeliga sonnet. Plaanivälise faili korral käivitatakse `tools/check-owners.sh` koos selle failiga.
12. **Tulemuses ajakulu ja tokenid.** Skill kirjutab etappide ajad (`date`) plaani jaotisse `## Ajakulu`. Tulemuses on etappide ajad ja kokku, kinnituse ooteaeg eraldi. Tokenid ainult siis, kui tööriist neid annab, muidu "ei ole teada".
13. **Test: näidispilet NAIDE-101, sammud 1 kuni 4.** Ajakulu sekundites: sisend 3 s, otsus 2 s, spec 5 s, plaan 12 s, kokku 22 s (ilma kinnituseta). Mudel: sessiooni mudel claude-haiku-5-5, mitte sonnet, sest alamagent `analyst` ei ole selles keskkonnas paigaldatud. Tokenid ei ole teada. Test tehti kaustas scratchpad/ticket-run, kursuse repos koodi ei muudetud.
14. **Test: NAIDE-101 täielik ring.** Plaan v1 kinnitati testis, v1 oli puudulik (failinimi [küsi]). Peatus, plaan v2 kinnitati. Testid enne koodi (punased), siis realiseerimine (rohelised), check-owners exit 0. Ajakulu töö: 65 s (planeerimine 22, testid 7, realiseerimine 5, ülevaade 31). Kinnituse ooteajad eraldi. Mudel: sessioon claude-haiku-5-5, alamagendid puudusid. Tokenid ei ole teada. Test tehti kaustas scratchpad/ticket-run.
15. **Kinnitus, lead ja verify reeglid.** Kinnitus ei ole valmis, kui plaanis on `[küsi]`. Mitu omanikku nõuab leadi, lead puudumisel peatutakse. Verify-käsk ei tekita genereeritud faile (`PYTHONDONTWRITEBYTECODE=1`). Need reeglid tulid testist NAIDE-101.
16. **Test: NAIDE-101 plaan v3, lead-reegel.** Plaan v3 kinnitati (13:42:29). Sammud S2 ja S3 on eri omanikud, lead puudub, seega skill peatub sammus 6 ja arendust ei tehtud. See on uue reegli esmane test ja see töötas.
17. **Test: NAIDE-101 plaan v4, lõpuni.** Lead-reegli tõttu v3 peatus sammus 6. v4 on üks omanik (implementer). Kinnitus, testid punased (5 viga), realiseerimine rohelised (5/5), check-owners exit 0 pärast plaani commit'i. Ajakulu töö 22 s (testid 7, realiseerimine 3, ülevaade 12), kinnituse ooteaeg 21 s eraldi. Mudel: sessioon claude-haiku-5-5, implementer ei olnud paigaldatud. Tokenid ei ole teada. Leitud: plaani muudatus pärast baseline'i blokeerib check-owners'i, kinnitatud plaan tuleb commit'ida enne arendust. Test tehti kaustas scratchpad/ticket-run-v3.
18. **check-owners: commit'i ei nõuta.** Kinnitatud plaani ei pea commit'ima. check-owners.sh saab argumentideks kõik lubatud failid (plaan, spec ja plaanis nimetatud failid) ja kontrollib kõike muud. Testis: plaan ilma argumendita blokeeris, plaan argumendina läbis, lubamatu fail blokeeris. Tühistab punkti 17 commit'i soovituse.
19. **Test: NAIDE-101 ring 2, ilma commit'ita.** Sama kinnitatud plaan v4. Testid punased (5 viga), siis rohelised (5/5). check-owners exit 0, argumentideks kõik lubatud failid, ilma commit'ita. Töö kokku 21 s. Tokenid ei ole teada. Test kaustas scratchpad/ticket-run-v4.
20. **Ticket-plan uuendab handover'it.** Kui `docs/handover.md` on olemas, uuendab skill tulemuse lõpus selle kuupäeva, kontrollitud, lahti ja järgmise sammu. Faili puudumisel ta ei loo seda. Handover kirjutatakse pärast check-owners'it.
21. **Test: handover ringi lõpus.** Handover tekib projekti enda loomisel mallist `templates/docs/handover.md`, skill seda ei loo. Testis: fail loodi ja täideti testprojekti väärtustega (ei jäänud `[TÄIDA]` kohti). Puuduva failiga kaustas skill seda ei loonud. Uuendus tehti käsitsi samal reeglil, skill ei käivitunud päriselt.
22. **Handover loob skill ise.** Inimene ei tea, millal ja mis sisuga faili luua, seega skill loob `docs/handover.md` puudumisel ise samade jaotistega. Teadaolevad käsud tulevad plaanist ja `docs/stack.md`-st, teadmata väärtus on `[küsi]`. Lead-preflight ja LEAD.md eeldusreegel on endiselt eraldi küsimus.
23. **Lead loob handover'i ise.** Lead ei peatu, kui `docs/handover.md` puudub, vaid loob selle samade jaotistega. Eelkontroll (`lead-preflight.sh`) ainult teatab, ei peata. LEAD.md versioon 1.9.0.
24. **LEAD.md: commit'i nõue eemaldatud.** Kasutaja commit'ib ise, kui vaja. Eemaldatud punkt "iga töö on üks commit" ja "commit teeb alati lead". Alamagendi ja push'i reegel jääb. LEAD.md versioon 1.10.0.
25. **Ülevaate märk `Viga` ja routing.** Ticket-plan ütles samal ajal, et skill teeb parandusi ise (rida 29) ja et parandust teeb implementer (rida 31). Reviewer ei tea, kas viga on koodis või spec-is, seega märgib ta selle iga leiu juures: `Viga: kood | spec | ebaselge`. Reviewer ei suuna. Routija (lead, või skill ilma leadita) rakendab reeglit: `kood` → parandus implementer'ile, `spec` või uus fail → uus plaaniversioon ja kinnitus, `ebaselge` → küsi kasutajalt. Tulemus: `check_course.py` PROBLEMS 0. `md_vaade.py`: 56 md-faili.
26. **Mudeli märkus lessonis 0007.** Enne alustamist: tippmudelid on kasutusel, praegune rollijaotus töötab, tõsta ainult vajadusel ja mõõdetult. Märkus ei nimeta mudeli nime. Allikat "paljud arendajad" väitele ei ole.
27. **Kõigi 28 lessoni harjutused ümber tehtud.** Iga harjutus toetub nüüd näitele (failipuu, käsu väljund, kood, tabel või näidisfail), mis on sünteetiline või kursuse malli koopia ja on selgelt märgitud. Igas harjutuses on sammud, oodatud tulemus, levinud viga ja kontroll. Mõned harjutused on liidetud (näiteks 0005, 0006, 0016). 0011 kasutab nüüd kursuse malle, mitte autori sünkroonimisskripti, ja 0001 ei viita enam ajutistele arvudele. Tööriistade väljundeid, mida siin ei saanud käivitada (spec-kit, workflow, Copilot CLI), kirjeldab lesson allikate järgi ja jätab kontrolli õpilasele. Lessonite ajahinnangud ("Umbes N minutit") tõstetud, sest sisu on pikem. Versioonid tõstetud igas muudetud lessonis. Kontroll: check_course PROBLEMS 0.
28. **Harjutused kui keisid: vibe, kontekst, spec, päris käivitustega.** Iga lessoni harjutus näitab, mis tegelikult juhtub: üks vibe coding keis, mis läbib testid, ja 1 kuni 3 kontekstipõhist või spec-driven keist, mis näitavad punast ja rohelist väljundit. Kasutatud on päris pytest, git, grep, diff ja kontrollskripte (kursuse malli failid või koopiad). Mõned tööriistad (agent, spec-kit, workflow, Copilot CLI) ei käivitu siin, need kirjeldatakse keisina koos kontrolliga. Keised on kirjutatud näited, mitte agendi logid. Pilootides on 0005, 0014, 0016, 0017, 0018, 0019, 0020 ja ülejäänud 21 lessonit samas struktuuris. Kontroll: check_course PROBLEMS 0. **Korrigeeritud 2026-12-26:** vibe keis jäi ainult lessonisse 0005, teistes on kontekst- ja spec-variant, vt ülal.

## Files Changed

- `templates/claude/skills/naide/SKILL.md` ja `templates/github/skills/naide/SKILL.md`: uued näiteskillid, versioon 1.
- `templates/README.md`: naide read skillide tabelis (Claude ja Copilot).
- `templates/**` 13 faili: tühi rida enne listi (ainult vormindus). `ticket-plan` v9 (mõlemad), `dependency-review` v1.1 (mõlemad), `copilot-instructions.md` v1.1.
- `reference/agendi-ja-skilli-formaat.html`: versioon 4, Copilot-pealkiri lingib Copilot näitele.
- `reference/ticket-plan.html`: v8 -> v10, lingid sammudele, jaotistele 12 ja 13 ning näidetele.
- `reference/spec-driven.html`, `reference/arendusvoog.html`: spec-mall ja asukoht, versioon 3.
- `lessons/0017`, `0022`: stack-mall lingitud, versioon 4.
- Ülejäänud lessonid (0002, 0003, 0009, 0014, 0021, 0023, 0024, 0027) ja referentsid (agendi-ja-skilli-formaat, ai-security-checklist, cross-tool-config-map, glossary, instruction-layers, katsetused, lead-ja-juhtimine, projekti-struktuur, sisseviimine): md-lingid, versioon +1.

- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: ülevaate ring, v10.
- `reference/ticket-plan.html`: ülevaate samm, jaotis 9, Tulemuse mall, v11.
- `tasks/lessons.md`: uus, õppetunnid (tühi rida listi ees, skilli ja lehe vastuolu).
- `tools/md_vaade.py`: projektiteede alias (`docs/stack.md` jne), md-nimed tavatekstis lingiks, mallide eelistus. Vaated genereeritud uuesti.
- `reference/ticket-plan.html`: käivitamise variandid sammu 1 alla (a, b). v15.
- `lessons/0027`: v4, käivitamise variandid alamlistina. `reference/sisseviimine`: v5, tagasivõtmise variandid alamlistina.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: sisend lubab .txt, v14. `reference/ticket-plan.html`: jaotis 3, v16. `lessons/0027`: punkt 1, v5.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: plaanivälised muudatused, plaani kirjutab analyst (sonnet), check-owners, ajakulu, v17. Plaanimall: Tulemuse read ajakulu ja tokenid. `reference/ticket-plan.html`: sammud 3 ja 6, jaotis 9, Tulemus, v19.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: ajakulu sekundites, mudel etappide kaupa, v18. `reference/ticket-plan.html`: v20. Plaanimall: mudel ja aeg.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: kinnitus `[küsi]` korral, lead-reegel, verify-käsk, v19. `reference/ticket-plan.html`: jaotised 4, 6 ja 12, v21.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: check-owners argumendid, commit'i ei nõuta, v20. `reference/ticket-plan.html`: v22.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: handover uuendus tulemuses, v21. `reference/ticket-plan.html`: samm 8, v23.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: handover loob skill, v22. `reference/ticket-plan.html`: v24.
- `templates/docs/lead/LEAD.md`: handover loob lead, eeldused, v1.9.0. `templates/tools/lead-preflight.sh`: handover teade, mitte peatus.
- `templates/claude/agents/reviewer.md` v1.1, `templates/github/agents/reviewer.agent.md` v1.2: iga leiu juures märk `Viga: kood | spec | ebaselge`.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md` (identsed): ülevaate ring routitakse `Viga` märgi järgi, v23. Ülevaate jaotis lisab märgid.
- `templates/docs/lead/LEAD.md`: sektsioon 4 routingu reegel, v1.11.0.
- `reference/ticket-plan.html`: ülevaate samm, v25.
- `vaade/`: genereeritud uuesti (`tools/md_vaade.py`).
- `lessons/0007-mudeli-valik.html`: märkus enne alustamist (tippmudelid on kasutusel, praegune rollijaotus töötab, tõsta ainult vajadusel ja mõõdetult), v3.

- `lessons/0001` kuni `lessons/0028`: harjutuse jaotis ümber kirjutatud (näide, samm-sammuline juhend, oodatud tulemus, levinud viga, kontroll), versioonid tõstetud. `lessons/0007`: mudeli märkus enne alustamist.
## Result

- `check_course.py`: PROBLEMS 0. Lingid 1804, katkised 0, orvud 0.
- Jäänud linkimata, otsus hiljem: kuus md-nime kviisi nuppudes ja koodiplokkide md-nimed (NOTES punktid 7 ja 8).

## Technical Details

- Kviisi nupus lingi ei tohi olla (`check_course.py` keelab), seega need jäävad.
- Näiteskillid on mõlemas variandis. Lehe `reference/agendi-ja-skilli-formaat` Copilot-pealkiri lingib Copilot näitele.

# 2026-12-25 - Struktuurne läbivaatus: mallilingid vaadetele

**Kuupäev:** 2026-12-25

## Issues Fixed

1. **Mallifailid lingita või toorfailidena.** Lessonites ja referentsides viidati mallidele kas ilma lingita (`check-owners`, `lead-preflight`, `verify-gate` tekstis) või otse toorfailidele (`../templates/tools/*.sh`, `../templates/workflows/*.yml`). Lahendus: kõik 55 vaadet on nüüd lingitud, toorfailide lingid suunatud vaatelehtedele (7 lehte, ~20 linki), kolm tekstimainimist lingitud.

## Files Changed

- `lessons/0016`, `0018`, `0025`, `0027`: lingid vaatele, versioon.
- `reference/agentide-komplektid`, `arendusvoog`, `katsetused`, `lead-ja-juhtimine`, `sisseviimine`: lingid vaatele, versioon.
- `index.html`: ei muutunud.

## Result

- Vaated lingitud 55/55 (varem 52/55).
- `check_course.py`: PROBLEMS 0. Lingid 1723, katkised 0, orvud 0.
- Sticky riba 220/220 kontrolli (110 lehte, 2 laiust).
- Kriipsud 0. Kõik õppetunnid ja referentsid kannavad versioonirida.

## Issues Fixed

1. **6 frontmatterit YAML-vigased.** `description:` sisaldas ": " ilma jutumärkideta: `claude/agents/architect.md`, `claude/agents/security.md`, `claude/skills/ticket-plan/SKILL.md`, `github/agents/architect.agent.md`, `github/agents/security.agent.md`, `github/skills/ticket-plan/SKILL.md`. Põhjus: plain scalar. Lahendus: jutumärgid. Kontroll: kõik 28 agendi ja skilli frontmatter parsib YAML-iga.
2. **11 Copilot agenti `model: [TÄIDA: ...]`** parsiti nimekirjaks, mitte stringiks. Lahendus: `model: "TÄIDA: ..."`.
3. **Tsitaadid, mis ei klappinud kontrollitud lehtedega:** 0001 "If unset, all tools."; 0006 Copilot-väide asendatud dokumenteeritud faktiga; 0009 ja 0010 tsitaadid eemaldatud; 0015 ja `projekti-struktuur`, `sisseviimine` "Longer files consume more context and reduce adherence."; 0023 "...existing files"; `spec-driven.html` kaks tsitaati parafraasiks ja Fowleri tsitaat kolmanda taseme kirjeldusega.
4. **0008 Q3 eeldas Copilot `/compact` fookuse argumenti**, mida dokumentatsioon ei kinnita (Claude-s on). Küsimus: "Mida teeb /compact?", õige vastus D (kokkuvõte säilitab juhised ja plaani). Tabel: fookuse argument kontrollida `/help`-iga.
5. **0016 "väärtus /model abil"** ei klapi: mudeli väärtust ei kirjeldata. Lahendus: mudeli nimi, mida plaan lubab.
6. **0018 mudelireegel ei klappinud mallidega.** Tekst: "lead ja reviewer odavad, implementer tavaline". Mallid: implementer haiku, reviewer sonnet. Lahendus: tekst mallidega ühtseks.
7. **Viga, mida ei olnud:** 0007 "Kirjuta /model üks kord, see jääb igavesti" on viktoriini vale vastusevariant, mitte lessoni väide. Muudetud ei ole.

## Files Changed

- `templates/github/agents/*.agent.md` (11), `templates/claude/agents/architect.md`, `security.md`, `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: frontmatter ja versioonimärk.
- `lessons/0001`, `0006`, `0008`, `0009`, `0010`, `0015`, `0016`, `0018`, `0023`: tsitaadid, loogika, versioon.
- `reference/spec-driven.html`, `projekti-struktuur.html`, `sisseviimine.html`: tsitaadid, versioon (spec-driven).
- `vaade/`: genereeritud uuesti.
- `tasks/todo.md`, `NOTES.md`, `HISTORY.md`.

## Result

- Frontmatter: 28/28 parsib YAML-iga; Copilot `model` on string.
- `check_course.py`: PROBLEMS 0. Tähejaotus A 20, B 21, C 22, D 21 (muutumatu). Lingid 1719, katkised 0, orvud 0.
- Kinnitatud ametlike allikatega: Copilot tööriistade aliased, `tools: []`, instructions pinnad, deny võidab, `/speckit-*` vorm, `init --here --force`, upgrade `--force`, "Do not manually edit...", Claude CLAUDE.md 200 rida, AGENTS.md fallback, deny-ask-allow, `isolation: worktree` (ainult Claude), mitu Claude-tsitaati.

## Technical Details

- Tsitaatide kontroll: iga väide kontrolliti allika sõnasõnalise tekstiga. Mida ei leitud, muudetud parafraasiks või eemaldatud.
- Osmani tsitaadid (Don't write it and forget it, small focused context, define done, version history) kinnitati Osmani lehel; spec-kit ei ütle neid.
- Jäi lahtiseks: lead'i tööriistad (Edit, Write, Bash) vs roll "delegeeri"; security-agendi Bash; mõned Copilot-väited (assisted režiim, "Miljoni tokeni kontekst") ja arXiv "may be discarded" tsitaat.
- Kursus ei ole git-is.

## Issues Fixed

1. **Link kviisi vastusenupu sees.** 9 nuppu 7 lessonis (0002, 0003, 0009, 0013, 0015, 0016, 0017). Põhjus: `<a>` `<button>` sees on kehtetu HTML, ja `quiz.js` loeb klõpsu vastuseks. Testis: klõps lingile salvestas vastuse (0002, Q2 märgiti valeks). Lahendus: link nupust välja, tekst jäi. `check_course.py` keelab edaspidi.
2. **Kordavad kviisid paarislessonites.** 0018 ja 0026 Q1 ja Q3 olid sõnasõnalised koopiad, 0017 ja 0022 Q1 ja Q2 peaaegu. Lahendus: 0022 Q1 (ADR), Q2 (konstitutsioon) ja 0026 Q1 (faasi nõuded), Q3 (vea parandus eraldi) asendatud jaotistest 3 ja 4 tulenevate küsimustega. Õige täht jäi samaks.
3. **0007 Q2 sõnastus** kohmakas ("Mis maksab suurem kontekstiaken?"). Nüüd: "Mis kulub rohkem, kui valid suurema kontekstiakna?"
4. **`<title>` ei klappinud h1-ga.** 0010 ja 0013. Ühtlustatud.
5. **Mobiili sticky riba oli 121 px kõrge** (5 rida). Lahendus: valik ja "Viited" samal real, edenemisriba õhukese reana. Nüüd 90 px.
6. **0004 jaotis 2** algab Claude'ist. Otsus: jääb (tahtlik võrdlus).

## Files Changed

- `lessons/0002`, `0003`, `0009`, `0013`, `0015`, `0016`, `0017`: link kviisi nupust eemaldatud.
- `lessons/0022`, `0026`: kaks kviisi asendatud.
- `lessons/0007`: Q2 sõnastus.
- `lessons/0010`, `0013`: `<title>`.
- `lessons/0002`, `0003`, `0007`, `0009`, `0010`, `0013`, `0015`, `0016`, `0017`, `0022`, `0026`: versioon +1.
- `assets/style.css`: mobiili riba (`select` ja `.ribanav-viited` reeglid).
- `tools/check_course.py`: kontroll linkidele kviisi nuppudes.
- `NOTES.md`, `tasks/todo.md`: seis ja partii 35.

## Result

- `check_course.py`: PROBLEMS 0. Tähejaotus A 20, B 21, C 22, D 21 (muutumatu).
- Lingid: 1716 (10 kviisi lingi eemaldamine), 0 katkist, 0 viiteta lehte.
- Sticky riba: 220/220 kontrolli, mobiilis 90 px.
- Kordavaid kviisiküsimusi ei ole enam.

## Technical Details

- Kviisi nupu sees oleva lingi klõps: `quiz.js` seob klõpsu nupu külge (`btn.addEventListener('click')`), sündmus mullitub lingilt nupule, seega vastus salvestatakse ja link avaneb.
- Mobiilis `.ribanav-sisu select` saab `flex: 1 1 10rem`, et valik läheks teisele reale koos "Viited" nupuga. Lähtelaius 0 jättis valiku nähtavaks ainult kujutava nooleni.
- Versioon tõuseb iga muudetud lessoni puhul ühe võrra, nagu CLAUDE.md nõuab.
- Kursus ei ole git-is.

# 2026-12-24 - Kursuse läbivaatus: viiteta mallid, kviisid, sisu, versioonid

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Kolm malli ilma vaate ja lingita.** `templates/workflows/verify-gate.yml`, `templates/tools/check-owners.sh` ja `templates/tools/lead-preflight.sh` olid tekstis mainitud, aga neile ei viinud ükski link. Põhjus: `md_vaade.py` töötles ainult `.md`-faile ja `check_course.py` ei kontrollinud orvu-malle. Lahendus: generaator renderdab koodifailid koodiplokina ja checker nõuab vaate olemasolu.
2. **Kviiside õige vastus oli 49% juhtudest B.** 41 õiget vastust 84-st olid B. Lahendus: 20 kviisi õige vastus viidi teisele tähele. Tulemus A 20, B 21, C 22, D 21.
3. **0017 kasutas spec-kit katse tulemust enne, kui lugeja seda õppinud on.** Jaotis 1 viitas 0025-le. Lahendus: näide tõstetud 0022 jaotisse 2 ja 0017 sai üldise lause.
4. **Copilot ei olnud Claude'i ees.** 0001 jaotis 1 ja 0003, 0005, 0008 alustasid Claude'i allikaga. Lahendus: Copilot-lause enne Claude'i. 0004 jäi, sest jaotis 2 on tahtlikult Claude'i võrdlus.
5. **Versioonid olid ebaühtlased.** Lessonitel oli ainult kuupäev, versiooninumbrit ei olnud. Lahendus: iga lesson ja referents kannab rida "Viimati uuendatud: 2026-12-24, versioon N". Versioon 1 on seis enne partii 34, versioon 2 on partii 34 järel muudetud lessonid (17 tk). Referentsidel on versioon 1 (23 tk); arendusviisid v1, katsetused v2 ja ticket-plan v7 säilisid.
6. **Mobiilis murdusid tabelisõnad** (0014: "progressifai / l"). Põhjus: `overflow-wrap: anywhere` td ja th lahtritele. Lahendus: reegel eemaldatud td ja th-lt.
7. **NOTES.md oli vananenud.** Ütles 27 õppetundi ja loetles tsitaadid valesti. Lahendus: uuendatud, avatud punktid täpsustatud.

## Files Changed

- `tools/md_vaade.py`: koodifailide (`templates/workflows/*.yml`, `templates/tools/*.sh`) vaated; kataloogi nimi "Vaadatavad failid".
- `tools/check_course.py`: uued kontrollid (versioonirida, malli vaate olemasolu).
- `assets/style.css`: mobiili tabeli `overflow-wrap` reegel.
- `lessons/0001`, `0003`, `0004`, `0005`, `0006`, `0008`, `0010`, `0012`, `0016`, `0017`, `0018`, `0020`, `0021`, `0022`, `0025`, `0026`, `0028`: kviiside vastused ümber (0001, 0003, 0004, 0006, 0008, 0010, 0012, 0016, 0017, 0018, 0020, 0021, 0022, 0025, 0026, 0028); sisu (0001, 0003, 0005, 0008, 0017, 0022).
- Kõik 28 lessonit ja 26 referentsi: versioonirida (lisatud või uuendatud).
- `vaade/`: genereeritud uuesti; kõik vaated saasid uue kataloogi nime, 3 uut koodivaadet.
- `NOTES.md`, `tasks/todo.md`: seis ja partii 34.

## Result

- `check_course.py`: PROBLEMS 0. Kviiside jaotus A 20, B 21, C 22, D 21.
- Lingiaudit: 1726 linki, 0 katkist, 0 viiteta HTML-lehte, 110 HTML-lehte.
- Sticky riba: 220 kontrolli (110 lehte, 1280 px ja 390 px), kõik korras, JS-vigu ei ole.
- Mobiilis tabel: "progressifail" terve, "feature-nimekiri" murdub sidekriipsu kohalt.
- Kriipsud: 0.
- Jäi lahtiseks: verify-gate käsu kuju katsete logis (NOTES.md, otsus), 0028 keelekontroll, inglise tsitaadid.

## Technical Details

- Koodivaade: `md_vaade.py` lisab `# <tee>` pealkirja ja koodiploki. Keel `yaml` või `bash` vastavalt laiendile. Vaade on genereeritud, käsitsi ei muudeta.
- Versioonirida on kohe pärast `<p class="lede">` (lessonid) või samuti pärast lede'it (referentsid), nagu `ticket-plan` juba tegi.
- Kviiside muudatus vahetab nuppude tekstid (`data-answer` jääb samaks) ja uuendab `data-correct`. Vastused, mis viitasid teistele valikutele ("kõik", "mõlemad"), jäeti puutumata.
- Katsete registri logid (`reference/katsetused.html`) jäid muutmata, et need ei muutuks ajalooliseks valeandmeks.
- Kursus ei ole git-is. Enne muudatusi tehti varukoopia scratchpadi.

# 2026-12-24 - Sticky riba mobiilis kokku

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Sticky riba oli mobiilis 129 px kõrge.** Tekst murdus kolmeks reaks ja edenemine kattis rea. Lahendus: nav-lingid ühel real, valik teisel, edenemine õhuke riba (4 px) kolmandal. Kõrgus 85 px (avaleht 81 px).

## Files Changed

- `assets/style.css`: mobiili media-päring (max-width 560px): riba padding, vahed, valiku ja edenemise järjekord, edenemise tekst peidetud.

## Result

- Riba mobiilis 85 px (oli 129 px). Sticky töötab, horisontaalset ülevoolu ei ole.
- Desktop ei muutunud (muudatus on ainult media-päringus).

## Technical Details

- Mobiilis on edenemise tekst ("Kviisid x / y, õigesti z") peidetud, riba jääb. Tekst on ikka DOM-is ja nähtav laiemal ekraanil.

# 2026-12-24 - Õppetundide 0027 ja 0028 vahetus, ticket-plan versioon 7, Copilot esimeseks

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Järjekord.** Pileti plaan (ticket-plan) oli 0028 ja võrdlus ja otsus 0027, kuigi otsus peab tulema spec-haru viimaseks. Vahetatud: pileti plaan on 0027, võrdlus ja otsus 0028.
2. **Ticket-plan versioon.** Kolmes kohas oli erinev versioon: skill 7, referents 5, õppetund 4. Ühtlustatud versioonile 7 (kuupäev 2026-12-24).
3. **Copilot esimeseks.** Pileti plaani õppetunni §3 esitas Claude käsud enne Copilot-i ja Copilotis puudus lead-käsk. Copilot on nüüd esimene, lead-käsk on mõlemal (`copilot --agent lead`, `claude --agent lead`).
4. **Spec-kit viited kontekstipõhises harus.** 0017 ja 0018 viited spec-kit'i katsele on märgitud ja suunavad katsete registrisse.
5. **Vahemiku lõpp.** Indeksis ja spec-driven juhendis ei olnud vahemiku lõpp ega järjestus enam õige pärast vahetust; parandatud.

## Files Changed

| Vana fail | Uus fail |
|---|---|
| `0028-pilet-plaaniks.html` | `0027-pilet-plaaniks.html` |
| `0027-voordlus-ja-otsus.html` | `0028-voordlus-ja-otsus.html` |

- `lessons/0027-pilet-plaaniks.html`: number, Copilot-first §3, lead-käsud, versioon 7, järgmine õppetund 0028.
- `lessons/0028-voordlus-ja-otsus.html`: number, viimane õppetund ("Spec-driven moodul lõpeb siin").
- `lessons/0021`, `0025`, `0026`: viited ja järgmise õppetunni link ümber nummerdatud.
- `lessons/0017`, `0018`: spec-kit'i katse viide ja link katsete registrisse.
- `index.html`, `assets/nav.js`: õppetundide järjekord, vahemiku lõpp 0028.
- `reference/ticket-plan.html`: versioon 7. `reference/spec-driven.html`, `reference/arendusviisid.html`, `reference/katsetused.html`: viited ümber nummerdatud.
- `NOTES.md`: vahemik 0001 kuni 0028; inglise tsitaatide õppetund on 0028.

## Result

- Järjestus: 0026 suur migratsioon, 0027 pileti plaan (ticket-plan), 0028 võrdlus ja otsus. Spec-driven haru lõpeb 0028-ga.
- `python3 tools/check_course.py`: PROBLEMS 0. Next-step ahel 28/28, nav.js vastab failidele, orbiitlehti ei ole.

## Technical Details

- Ajaloo kirjed (vanad `HISTORY.md` read) jäävad vana numbriga; kehtiv numeratsioon on see, mis on ülal tabelis.
- Lingid vanale failinimele muutuvad selles failis plain tekstiks; see on ajaloo kirje, mitte viide.
- Versioonimärgid: lesson 0027 on versioon 7, sama mis `templates/*/skills/ticket-plan/SKILL.md`.

# 2026-12-24 - Linkide, versioonide ja õppetundide järjekord (teine vaatus)

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Kursuse skriptid ilma lingita.** `check-owners.sh`, `lead-preflight.sh` ja `verify-gate.yml` olid õppetundides ja juhendites mainitud ilma lingita. Põhjus: `tools/md_vaade.py` teenindab ainult `.md` faile, skriptidele vaatelehte ei ole. Lahendus: viited `templates/` failidele. `RESOURCES.md` viide lingiti `vaade/RESOURCES.html`-ga.
2. **Allikal puudus kuupäev.** `lessons/0017` Allikad: lisatud 2026-12-23, sama mis viidatud 0022 jaotisel 9.
3. **Versioon puudus seitsmel failil.** `templates/AGENTS.md`, `CLAUDE.md`, `copilot-instructions.md`, `claude/agents/lead.md`, `github/agents/lead.agent.md` ning mõlemad `dependency-review/SKILL.md` said `Versioon: 1.0, 2026-12-24`.
4. **Aegunud kommentaar ja pealkiri.** `assets/style.css` kommentaar "ainult õppetund 0015" (riba on kõigil lehtedel). `assets/nav.js` 0001 pealkiri ühtlustatud h1-ga: "Luba elab".
5. **NOTES.md.** Referentside arv 24 -> 26. Avatud punkt "0011 harjutus puudub" eemaldatud, sest harjutus lisati eelmises kirjes.
6. **Pikk kriips.** Ajaloo kirjes ühes kohas pikk kriips asendatud tavalise kriipsuga.
7. **Õppetundide järjekord.** Turvateema (ebausaldusväärne sisend) asus mõõtmisploki keskel ja 0009 pani Claude Code enne Copilot CLI-d, kuigi projekti reegel on Copilot esimene. Lahendus: 0009 jaotised vahetatud (Copilot enne). Sisend liigutatud 0010-ks ja ülejäänud kolm nihutatud ühe võrra.

| Vana fail | Uus fail |
|---|---|
| `0013-sisend-ja-oigused` | `0010-sisend-ja-oigused` |
| `0010-uhtlus-projektides` | `0011-uhtlus-projektides` |
| `0011-mootmine` | `0012-mootmine` |
| `0012-juhend-on-hupotees` | `0013-juhend-on-hupotees` |

## Files Changed

- `lessons/0009-load-ja-saladused.html`: jaotised 1 ja 2 vahetatud, järgmise õppetunni link 0010.
- `lessons/0010`, `0011`, `0012`, `0013`: failid ümber nimetatud (tabel ülal), pealkirjade numbrid, järgmise õppetunni lingid.
- `lessons/0014-pikad-ulesanded.html`: "Edasi lugemiseks" enam ei linki eelmist õppetundi (0013).
- `lessons/0012`, `0017`, `0019`, `0020`, `0022`, `0023`: "Edasi lugemiseks" enam ei dubleeri järgmist õppetundi (see on juba next-step plokis).
- `lessons/0011-uhtlus-projektides.html`: allika rida jagatud: autori repo failid ja kursuse mall eraldi.
- `lessons/0016`, `0017`, `0018`, `0025`, `0028`: skriptilingid; 0017 kuupäev.
- `reference/arendusviisid.html`: `RESOURCES.md` link. `reference/lead-ja-juhtimine.html`, `sisseviimine.html`, `arendusvoog.html`: skriptilingid. Kõigi lehtede viited õppetundidele uuendatud uute failinimedega.
- `index.html`: kaartide järjekord ja vahemike lõpp 0013 (juhend). `assets/nav.js`: õppetundide loend.
- `templates/AGENTS.md`, `CLAUDE.md`, `copilot-instructions.md`, `claude/agents/lead.md`, `github/agents/lead.agent.md`, `claude/skills/dependency-review/SKILL.md`, `github/skills/dependency-review/SKILL.md`: versioonimärk.
- `assets/style.css`: kommentaar. `NOTES.md`: referentsid, avatud punktid. `HISTORY.md`: vanade kirjete lingitud failinimed uuendatud, numbrid tekstis jäid samaks.
- `vaade/`: genereeritud uuesti.

## Result

- `check_course.py`: `PROBLEMS: 0`.
- Oma kontroll 107 HTML-lehel (sh vaade): 0 katkist linki, 0 katkist ankrut, 0 orvulehte, järgmise õppetunni ahel 0001 kuni 0028 korras.
- Sticky riba: CSS ei muutunud, brauseri kontrolli pärast ümbernumbrimist ei tehtud.
- Privaatsed viited (`lessons/0002`, `0006`, `0011` "Minu repo", `reference/glossary`, `cross-tool-config-map`, `instruction-layers`, `sync-checklist`) jäid alles. Kasutaja otsus: viited failidele ja agentidele peavad jääma.
- Edasi dubleerimine eemaldatud. NOTES.md avatud punkte selle osas ei ole.

## Technical Details

- Quiz edenemine salvestatakse failinime järgi (`quiz.js`). Nelja ümbernimetatud õppetunni edenemine brauseris algab nullist.
- Vanad kirjed `HISTORY.md`-s kasutavad vanu numbreid tekstis. Failinimede lingid on uuendatud, et vaates ei oleks katkiseid linke.
- Järgmise õppetunni ahel: arvutatud uue järjekorra järgi, kontrollitud skriptiga.

---

# 2026-12-24 - Sticky päis mobiilil; linkide ja loogika üle vaatus

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Sticky päis ületas mobiilil ekraani.** Õppetunni valik (select) oli 416 px lai ekraanil 390 px. Valik täidab nüüd mobiilil terve rea. Laiad tabelid ja pikad sõnad murduvad või kerivad ise, mitte kogu lehte.
2. **Indeksi alguse kirjeldus.** "Alus" jätkas ühtlust (0010) ja turvalisust (0013) nimetamata. Lisatud.
3. **Viide ilma lingita.** `reference/arendusvoog.html` mainis `tasks/todo.md` ilma lingita. Lisatud.

## Files Changed

- `assets/style.css`: valiku laius, mobiili murdmine (ainult alla 560 px), tabel kerib ise.
- `index.html`: "Alus" lause.
- `reference/arendusvoog.html`: `tasks/todo.md` link.
- `tasks/todo.md`: partii 33.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Sticky päis: 107 lehte (sh vaade) kontrollitud Chromiumis, töölaud 1280 px ja mobiil 390 px. Kõigil lehtedel on päis olemas, position sticky, top 0, ei ole sisu all, kerimine ei ületa laiust, JS-vigu ei ole. Enne parandust oli mobiilil 56 lehte horisontaalse kerimisega, nüüd 0.
- Linkigraaf: 0 katkist linki, 0 katkist ankrut, 0 lehte ilma sissetuleva lingita. Kõigil lehtedel on nav.js ja style.css.
- `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Katsete register: lead ja piirjuhud; logid kokkuvõteteks; 0011 harjutus; 0010 märkus välja

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Õppetundides olid pikad laborilogid.** 0021 (praktiline proov, constitution) ja 0025 (jaotis 10 käivitused, jaotis 11 tabel) said kirjelduse, tulemuse ja lingi registrisse. Käsud ja failipuu on `katsetused.html`-is.
2. **Katsete register kajastas ainult spec-kit'i.** Lisatud jaotis 2 (lead, L1-L5, plaani seis ja logi) ja jaotis 3 (piirjuhud, P1-P4). Üks register, mitte eraldi lehed. Lead-juhendi, ticket-plan'i ja 0028 juurde lisatud viide.
3. **0011 ei olnud harjutust.** Lisatud harjutus (baseline, muudatus, mediaan) ja jaotised ümber nummerdatud.
4. **0010 kohalik märkus.** Kahe tööprojekti Java-versiooni märkus eemaldatud, see ei ole õppematerjal.

## Files Changed

- `lessons/0011-uhtlus-projektides.html`: märkus eemaldatud.
- `lessons/0012-mootmine.html`: harjutus 5, jaotised 6-9.
- `lessons/0021-spec-kit-labor.html`, `lessons/0025-spec-kit-workflow.html`: logid kirjelduseks ja tulemuseks, viited registrile.
- `lessons/0028-pilet-plaaniks.html`, `reference/ticket-plan.html`, `reference/lead-ja-juhtimine.html`: viited katsete registrile.
- `reference/katsetused.html`: kolm jaotist (spec-kit, lead, piirjuhud), versioon 2.
- `tasks/todo.md`: partii 32.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- `check_course.py`: PROBLEMS: 0. Viktoriini õiged vastused ei muutunud.
- Lingid: 0 katkist, 0 katkist ankrut, 0 orbitaalset lehte.
- Register põhineb scratch-artefaktidel (plaani COMPLETED-märked, käivituse logid, testide väljund). Vana HISTORY kirje "S1 oli eelnevalt COMPLETED" ei vasta scratch `trial-lead2` seisule (seal S2-S4 avamata), register järgib artefakte.
- Pikki kriipse ei ole muudetud failides. Need asendati tavalise kriipsuga.

---

# 2026-12-24 - Kursuse läbivaatus: linkimine, nummerdus, mudelitabel, versioonid

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Failinimed ilma lingita.** 77 kohta (LEAD.md, CLAUDE.md, AGENTS.md, HISTORY.md, handover.md, copilot-instructions.md) lisati lingid vaate-lehtedele. Ühel lehel olid toorsed .md-lingid (0020), need suunati vaate-lehtedele.
2. **Lead-juhendi mudelitabel vale.** `lead-ja-juhtimine.html` jaotis 7: implementer oli sonnet ja reviewer haiku. Nüüd vastab agendifailidele ja LEAD 1.8.0: implementer haiku (xhigh), reviewer sonnet.
3. **Ülevaataja reegel puudus arendusvoost.** Lisatud: puhas kontekst, soovitavalt erinev mudel (sama, mis 0005 ja kontrollnimekirjas).
4. **Õppetund 0003 nummerdus katkes.** Jaotised "Mis kuulub..." ja "Mõõda, ära usu" olid nummerdamata, järgmised nihkusid. Nüüd 1 kuni 11. Lisatud viide viimastele muutustele.
5. **Õppetund 0027.** Viide `viimased-muutused` lehele (oli ainult indeksis).
6. **Õppetund 0016.** Lisatud viide `tools/lead-preflight.sh` skriptile.
7. **Õppetund 0028.** Allikad viitasid juhendi versioonile 4, nüüd 5.
8. **Juhend ticket-plan.** Alajaotised "10a/10b" olid jaotise 11 all valesti nummerdatud. Duplikaatlause eemaldatud, katsetuse sõnastus täpsustatud.
9. **Spec-driven jaotis 14.** Õppetunnid olid järjekorras 0021, 0017, 0018, 0019. Nüüd kasvavas järjekorras.
10. **Plaani mall (reference).** Lisatud piirjuhud ja testid.
11. **Versioonid.** `arendusviisid.html` sai versioonimärgi. 14 malli (claude ja github agendid backend, frontend, implementer, optimizer, reviewer, security; `docs/handover.md`; `templates/HISTORY.md`) said versioonimärgi `1.0, 2026-12-24`.

## Files Changed

- `index.html`, `lessons/*.html` (linkimine, nummerdus 0003, viited 0016, 0020, 0027, 0028), `reference/*.html` (lead-ja-juhtimine, arendusvoog, arendusviisid, plan-template, spec-driven, ticket-plan, viimased-muutused, sisseviimine ja teised failinimede lingid).
- `templates/claude/agents/*.md`, `templates/github/agents/*.agent.md`, `templates/docs/handover.md`, `templates/HISTORY.md`: versioonimärk.
- `tasks/todo.md`: partii 31.
- `vaade/` (genereeritud).

## Result

- `check_course.py`: PROBLEMS: 0 (54 faili, 28 õppetundi). Viktoriini õige vastus ei muutunud.
- `md_vaade.py`: OK, 51 md-faili.
- Linkigraaf: 0 katkist linki, 0 katkist ankrut, 0 lehte ilma sissetuleva lingita.
- Lahtised otsused (ei muudetud): 0010 lõpus kohalik märkus kahe tööprojekti kohta; 0011 puudub nimega harjutus; 0021 ja 0025 pikad laborilogid (võiks kolida `katsetused.html`); katsete register ei kata lead ja piirjuhtude katseid.

---

# 2026-12-24 - Piirjuhtude loend ja mutatsioonikontroll juhendis ja õppetunnis

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Piirjuhud jäid juhuslikuks.** Juhend 14 ja õppetund 0028 ütlesid, et piirjuhud peavad olema, aga mitte, kuidas need leida. Lisatud süstemaatiline loend: parameetrid (iga valikuline üksi, koos ja puudu), väärtused (tühi, tühikud, erisümbolid, piirväärtused) ja järjekord ning salvestus.
2. **Testid ei tabanud kohalikke muudatusi.** Lisatud mutatsioonikontroll: pärast rohelist komplekti tee kohalik muudatus. Kui komplekt jääb roheliseks, on lünk ja lisatakse piirjuht plaani.

## Files Changed

- `reference/ticket-plan.html`: versioon 4 → 5, jaotis 14 (süstemaatiline piirjuhtude loend, mutatsioonikontroll, piirang: täielikkust ei tõesta).
- `lessons/0028-pilet-plaaniks.html`: lõik piirjuhtude loendist ja mutatsioonikontrollist.
- `tasks/todo.md`: partii 30.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Katse tulemus (scratch `trial-piirjuhud`): naiivne komplekt tuvastas 0 mutanti 9-st, täielik 9/9 pärast lisatud piirjuhte. Kolm lünka (M7 tühikud CSV-s, M8 tagurpidi otsing, M9 ühepoolne vahemik) tuvastati alles pärast nende avastamist. Juhend ja õppetund kirjeldavad seda.
- `check_course.py`: PROBLEMS: 0. Lingikontroll: 0 katkist.

---

# 2026-12-24 - Piirjuhud ja integratsioonitestid: plaan, agendid, juhend

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Testide planeerimine rõhutas õnnelikku teed.** Plaani mallis ja näidistes on jaotis `Piirjuhud ja testid`: iga AC kohta piirjuht ja test, integratsioonitest mitme kihi korral.
2. **Lead ei nõudnud piirjuhte ega integratsioonitesti.** LEAD 1.8.0: plaan on puudulik ilma nendeta. Tester kirjutab piirjuhud esimesena. Enne valmis märkimist peavad need rohelised olema.
3. **Ticket-plan ei kohustanud testide järjekorda.** Skill v7 (Claude ja Copilot): testid enne koodi, piirjuhud esimesena, siis integratsioonitestid, siis põhijuht.
4. **Tester-agendid.** Claude ja Copilot tester: sama järjekord, versioon 1.1.

## Files Changed

- `templates/docs/lead/LEAD.md`: versioon 1.8.0, jaotised 2, 3 ja 4 (piirjuhud, integratsioon, valmis-kriteerium).
- `templates/docs/plans/_template.md`: jaotis `Piirjuhud ja testid`.
- `templates/docs/plans/_naide-plaan.md`, `templates/docs/plans/_naide-bugi-plaan.md`: piirjuhtude tabelid, S1/S2 järjekord.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: versioon 7, samm 6, reegel "Ära kirjuta ainult õnnelikku teed".
- `templates/claude/agents/tester.md`, `templates/github/agents/tester.agent.md`: versioon 1.1, samm 2.
- `reference/ticket-plan.html`: jaotis 14.
- `reference/verification-checklist.html`: kaks kontrollpunkti.
- `lessons/0028-pilet-plaaniks.html`: lõik testidest.
- `tasks/todo.md`: partii 29.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- `check_course.py`: PROBLEMS: 0 (54 faili, 28 õppetundi).
- `md_vaade.py`: OK, 51 md-faili.
- Lingikontroll: 0 katkist.
- Muudetud failides pikki kriipse ei ole.
- Praktiline katse tehtud scratch-projektis `trial-piirjuhud` (mutatsioonid M0 kuni M9). Naiivne komplekt (ainult õnnelik tee) tuvastas 0 mutanti 9-st. Täielik komplekt tuvastas esialgu planeeritud 6 mutanti. Planeerimata lüngad (tühikud CSV-s, tagurpidi otsing, ühepoolne vahemik) tuvastati alles pärast nende avastamist. See ei tõesta täielikkust.

---

# 2026-12-24 - Lead 1.7.0: commit reegel, HISTORY verify, Bash ahelad; agendite placeholderid stack.md-ks

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Commit reegel oli vastuoluline.** LEAD 1.7.0: commit teeb alati lead, alamagent ei commit'i ega push'i. Tester'i agendi lisatud sama märge.
2. **HISTORY verify oli nõrk.** LEAD 1.7.0: verify seob kirje päise versiooniga (`grep -q "LEAD-TEST v3" HISTORY.md`).
3. **Bash ahelad.** LEAD 1.7.0: `echo $?` ja ahelad on loa küsimise põhjus. Exit-koodi kontrollitakse eraldi käsuga.
4. **Agendimallid sisaldasid [TÄIDA] kohti.** Kataloogid ja verify-käsud on nüüd viidatud `docs/stack.md` jaotisele Verify. Projekt täidab ühe koha, mitte iga agendi.

## Otsus

- `strip()` jääb (eemaldab ka tabulaatori ja reavahetuse äärtelt). Kinnitatud plaan v3 ütleb "äärmised tühikud", seega uut plaaniversiooni ei tehta.

## Files Changed

- `templates/docs/lead/LEAD.md`: versioon 1.7.0, jaotised 0 ja 2a.
- `templates/claude/agents/{backend,frontend,sql,optimizer,tester}.md`, `templates/github/agents/{backend,frontend,sql,optimizer,tester}.agent.md`: viited `docs/stack.md`-le, tester'il commit-märge.
- `tasks/todo.md`: partii 28.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Katsetus 5 tulemus: LEAD-TEST v3 valmis (S1-S9 COMPLETED), kood `strip()`, testid 3/3 OK, owner check OK, worktree'd kustutatud.
- `check_course.py`: PROBLEMS: 0. Lingid: katkiseid 0.

---

# 2026-12-24 - Lead 1.6.0: alamagentide verify-luba ja spetsiifiline verify; katsetus 5 algas

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Alamagendid ei saanud verify-käske käivitada.** LEAD jaotis 0: projekti `.claude/settings.json` lubab verify-käsud. Lead guide jaotis 11 sama.
2. **Verify oli nõrk.** S5 verify leidis vana HISTORY kirje. LEAD jaotis 2a: verify peab tõestama just selle sammu tulemust.
3. **Plaani muutus ilma kinnituseta.** LEAD jaotis 2a: plaani muutus, ka täpsustus, on uus versioon ja uus kinnitus enne koodi.

## Files Changed

- `templates/docs/lead/LEAD.md`: versioon 1.6.0, jaotised 0 ja 2a.
- `reference/lead-ja-juhtimine.html`: jaotis 11.
- `lessons/0028-pilet-plaaniks.html`: katsetuses reegel muutus kaks korda, kood ootas kinnitust.
- `tasks/todo.md`: partii 27.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Katsetus 5 (scratch `trial-lead3`): plaan v3, kinnitatud kasutaja poolt. Tühikute reegel: ainult äärmised. Lead jätkab S6-st. Tulemus tuleb eraldi kirjega.
- `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Lead'i eelkontroll: eeldused ja agendifailid enne algust

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Puuduvad eeldused selgusid alles tööga.** Uus `tools/lead-preflight.sh` kontrollib enne esimest tööd eeldusfailid (`LEAD.md`, `tasks/todo.md`, `docs/handover.md`, `docs/stack.md`, `tools/check-owners.sh`, `CLAUDE.md` või `AGENTS.md`), plaani ja agendifailid. Reviewer kontrollitakse alati. Puudujäägid teatatakse kohe, lead peatub.
2. **Lead'i esimene samm.** `LEAD.md` versioon 1.5.0 ja lead-agendid: esimene samm on preflight.

## Files Changed

- `templates/tools/lead-preflight.sh`: uus skript.
- `templates/docs/lead/LEAD.md`: versioon 1.5.0, jaotis 0.
- `templates/claude/agents/lead.md`, `templates/github/agents/lead.agent.md`: samm 1.
- `reference/lead-ja-juhtimine.html`: jaotis 11.
- `templates/README.md`: uus rida.
- `tasks/todo.md`: partii 26.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Testitud scratch-projektis: positiivne (kõik olemas, exit 0) ja negatiivne (puuduvad `implementer` ja `CLAUDE.md`: loetletud, exit 1).
- Katsetus 3: lead peatus S2 enne, sest plaan ei täpsusta otsingu vastet ega tõstutundlikkust. Ootab kasutaja vastust.
- `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Lead'i eeldused: failid, töö-jälgija, lubatud käsud, logid repo-st väljas

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Lead peatus katsetuses kaks korda eelduste puudumise tõttu.** `LEAD.md` jaotis 0 nimetab nüüd eeldused: `tasks/todo.md`, `docs/handover.md`, `CLAUDE.md` või `AGENTS.md`. Ühe töö-jälgija valik on `CLAUDE.md`-s.
2. **Owner check nõudis luba.** Lubatud käsud on relatiivse teega (`tools/check-owners.sh fail ...`). Ühe käsu rida korraga, sest `&&` ja `echo` ahelad tekitavad loa küsimise.
3. **Käivituslogid olid repo's.** Logid hoitakse repo-st väljas. `.gitignore` katab `.claude/` ja `*.log`.

## Files Changed

- `templates/docs/lead/LEAD.md`: versioon 1.4.1, jaotis 0.
- `reference/lead-ja-juhtimine.html`: jaotis 11 uuendatud.
- `tasks/todo.md`: partii 25.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Katsetus 3 uue scratch-projektiga (failid templatest, relatiivne luba, logid väljaspool repo't). Tulemus on kirjas eraldi, kui lead lõpetab.
- `check_course.py`: PROBLEMS: 0 (kontrollitud enne katsetust).

---

# 2026-12-24 - Mudelid rollide kaupa: implementer haiku xhigh, reviewer sonnet; worktree kustutamine

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Reviewer opus oli kallis.** Reviewer on nüüd `sonnet` (kokkuhoid). Implementer on `haiku` ja mõtlemine `xhigh` (delegeerimisel). Erinevus implementerist säilib.
2. **Mudel ei olnud projektis kergesti muudetav.** `LEAD.md` jaotis 6 on tabel rolli kaupa: roll, mudel, effort, miks. Muutmise koht on kirjas.
3. **Worktree jäi pärast merge'i alles.** Lisatud lead agendi sammuks ja on juba `LEAD.md` jaotises 5.

## Files Changed

- `templates/claude/agents/implementer.md`: `haiku`, effort-märge.
- `templates/claude/agents/reviewer.md`: `sonnet`.
- `templates/github/agents/implementer.agent.md`, `templates/github/agents/reviewer.agent.md`: soovitus placeholderis.
- `templates/claude/agents/lead.md`, `templates/github/agents/lead.agent.md`: samm 7 worktree kustutamine.
- `templates/docs/lead/LEAD.md`: versioon 1.4.0, jaotis 6 tabel.
- `reference/model-criteria.html`: jaotis "Mudelid rollide kaupa".
- `tasks/todo.md`: partii 24.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Mudelite seadistus on kirjas ühes kohas (LEAD.md 6) ja agendi failides.
- `check_course.py`: PROBLEMS: 0. Lingid: katkiseid 0.

---

# 2026-12-24 - Ülevaataja puhtas kontekstis ja teises mudelis; lead'i katsetus scratch-projektis

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Ülevaataja reegel oli laiali.** Reegel "puhas kontekst, erinev mudel kui implementeril" on nüüd kõigis kohtades: `LEAD.md` (jaotis 4, versioon 1.3.0), lead-agendid, reviewer-agendid (claude: `model: opus`), projekti mallid (`CLAUDE.md`, `AGENTS.md`, `copilot-instructions.md`), `ticket-plan` skill v6 (ülevaade eraldi), juhendid (ticket-plan, lead, kontrollnimekiri, komplektid), mudeli kriteeriumid (uus jaotis), õppetunnid 0005 ja 0028.
2. **Lead'i katsetus scratch-projektis.** S1 oli eelnevalt COMPLETED; lead kontrollis selle verify, jätkas S2-st ja lõpetas S4-ni. Lisati vajalikud praktilised nõuded: lubatud Bash-käsud owner checkile, `.gitignore` kohalikele failidele, worktree kustutamine pärast merge'i (`LEAD.md` 1.3.1, jaotised 0 ja 5).
3. **Plaani puudus.** Katsetuses ei olnud täpsustatud, kas otsing on alamstring või täpne vaste. Lead valis täpse vaste ja märkis selle. Õppetund 0028 ja juhend lead-juhendis (jaotis 11) toovad selle välja.

## Otsus, mida tuleb kinnitada

- Reviewer mudel: `opus` (claude), kallim kui varem `haiku`. Kui kulu on oluline, saab muuta, aga mitte implementeri mudeliks.

## Files Changed

- `templates/docs/lead/LEAD.md`: versioon 1.3.1, puhas kontekst, praktilised nõuded, worktree kustutamine.
- `templates/claude/agents/reviewer.md`, `templates/github/agents/reviewer.agent.md`: puhas kontekst, erinev mudel.
- `templates/claude/agents/lead.md`, `templates/github/agents/lead.agent.md`: viide jaotisele 2a (numeratsioon korras).
- `templates/CLAUDE.md`, `templates/AGENTS.md`, `templates/copilot-instructions.md`: reegel.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: versioon 6, ülevaade eraldi.
- `reference/ticket-plan.html`, `reference/lead-ja-juhtimine.html` (jaotis 11), `reference/verification-checklist.html`, `reference/agentide-komplektid.html`, `reference/model-criteria.html` (uus jaotis).
- `lessons/0005-kontrollisilmus.html`, `lessons/0028-pilet-plaaniks.html`: lisatud selgitus ja katsetuse tulemus.
- `tasks/todo.md`: partii 23.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Lead'i katsetus (scratch `trial-lead`): S1-S4 COMPLETED, `tests` OK, `compileall` OK, HISTORY kirje olemas. Owner check ei jooksnud luba puudumise tõttu. Pärast kohalike failide ignoreerimist ja worktree kustutamist owner check läbib.
- `check_course.py`: PROBLEMS: 0. Lingid: katkiseid 0.

---

# 2026-12-24 - Lead juhib arendust plaani sammude järgi, COMPLETED märked ja jätkamine

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Plaan ei olnud sammude olek.** Plaani sammud on nüüd märgitud: `- [ ]` tegemata, `- [x] COMPLETED [kuupäev]` valmis verify järel, `- [!] FAILED` või `REOPENED` probleemi korral. Plaanile lisatud jaotis `Edenemine` (järgmine samm, viimane tulemus).
2. **Lead ei teadnud, kust jätkata.** Kursuse `LEAD.md` versioon 1.2.0: jaotis 2a. Alustab ainult kinnitatud plaaniga. Jätkab viimase COMPLETED sammu verify-ga kontrollimisega ja esimesest `[ ]` sammust. Mõlemas lead-agendis viide juhendile.
3. **Skill annab 4+ sammuga arenduse leadile.** Skill `ticket-plan` (versioon 5) teeb kuni kolm sammu ise. Neljast sammust alates ütleb kasutajale käivitada `claude --agent lead`.

## Files Changed

- `templates/docs/lead/LEAD.md`: versioon 1.2.0, jaotis 2a.
- `templates/claude/agents/lead.md`, `templates/github/agents/lead.agent.md`: viide jaotisele 2a.
- `templates/docs/plans/_template.md`: sammude vorm ja jaotis `Edenemine`.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: versioon 5, lead, jätkamine.
- `templates/docs/plans/_naide-bugi-plaan.md`, `templates/docs/plans/_naide-plaan.md`: sammud märgitud, `Edenemine`.
- `reference/ticket-plan.html`: uus jaotis 5 "Kes arendust juhib".
- `reference/lead-ja-juhtimine.html`: uus jaotis 10 "Plaan, sammud ja jätkamine".
- `lessons/0028-pilet-plaaniks.html`: lead-haru ja jätkamise harjutus (4 harjutust).
- `tasks/todo.md`: partii 22.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Lead ei ole taustaprotsess. Ta töötab peasessioonis (`claude --agent lead`). Plaan on ainus olek. Uuesti käivitamisel loeb ta plaani.
- Juhend ei jõustu iseenesest. Märge on tõend ainult siis, kui verify väljund on kirjas.
- Kontrollid: `check_course.py` PROBLEMS: 0, linkikontroll 0 katkist.

---

# 2026-12-24 - Õppetundide 'Edasi lugemiseks' ilma eelmise õppetunnita

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Õppetund 0028 linkis "Edasi lugemiseks" eelmisele õppetunnile 0027.** Eelmine õppetund on juba navigeerimises (0027 'Järgmine õppetund' ja sticky riba), seega see link oli üleliigne.
2. **Sama muster oli ka teistes õppetundides.** Eemaldatud eelmise õppetunni link 0015, 0017, 0018, 0020, 0021, 0022, 0024, 0025, 0026 ja 0028 'Edasi lugemiseks' jaotisest. Igas jaotises jäi vähemalt üks link.
3. **Reegel ja kontroll.** Kursuse `CLAUDE.md`-sse reegel. `tools/check_course.py` kontrollib nüüd, et 'Edasi lugemiseks' ei linki eelmist õppetundi.

## Files Changed

- `lessons/0015`, `0017`, `0018`, `0020`, `0021`, `0022`, `0024`, `0025`, `0026`, `0028` (HTML): eelmise õppetunni link eemaldatud 'Edasi lugemiseks' jaotisest.
- `tools/check_course.py`: uus kontroll.
- `CLAUDE.md`: reegel.
- `tasks/todo.md`: partii 21.
- `HISTORY.md`.

## Result

- `check_course.py`: PROBLEMS: 0. Lingid: katkiseid 0. Õppetundide järjestus ja 'Järgmine õppetund' lingid ei muutunud (kontrollitud 28 õppetundi).
- Kontroll on testitud: link eelmisele õppetunnile annab 'flagged', viide referentsile ei anna.

---

# 2026-12-24 - Pileti lahendus: kinnitus enne arendust kõigis teedes

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Kontekstipõhine ja bugi tee kirjutasid koodi ilma kinnituseta.** Skill `ticket-plan` (versioon 4) peatub nüüd kõigis teedes enne koodi. Kinnitus on plaani staatus `kinnitatud`. Enne seda skill koodi ei muuda. Muudatuse korral tekib uus plaaniversioon ja uus peatus.
2. **Plaani mallis puudus tee, kinnitus.** Lisatud `Tee ja põhjus` ja `Kinnitus` jaotised. Näidisplaanid vastavad peatusele: BUG-7 mustand ilma koodita, NAIDE-101 spec ootab ülevaadet.
3. **Juhend ja õppetund 0028 vastavad uuele järjekorrale.** Järjekord: sisend, otsus, plaan, peatus, ülevaatus ja kinnitus, arendus, verify, tulemus. Harjutus A (bugi) ja B (spec-driven) lõppevad kinnitusega.
4. **Linkid.** Õppetund 0028 on indeksis (kaart, rühm 0019-0028, tekst 0001-0028), nav.js loendis, 0027 järgmise lingina. Seotud dokumendid linkivad 0028-le: `arendusviisid`, `spec-driven` (õppetundide loend), juhend. Juhend linkib 0028-le. Väljaspool linke ei ole katkiseid.

## Otsus

- Kõigi teede kinnitus enne arendust. Agenti ei lisatud: skill on piisav, agent oleks mõistlik ainult pikale või paralleelsele tööle.
- Õppetund 0028 jääb spec-driven rühma lõppu, pärast võrdlust 0027. Suurus on 652 sõna, mediaan on 692, seega ei jaga.

## Files Changed

- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: versioon 4, peatus enne koodi.
- `templates/docs/plans/_template.md`: jaotised `Tee ja põhjus`, `Kinnitus`.
- `templates/docs/plans/_naide-plaan.md`, `templates/docs/plans/_naide-bugi-plaan.md`: peatuse olek.
- `reference/ticket-plan.html`: uus voo järjekord, kinnitus, näited.
- `lessons/0028-pilet-plaaniks.html`: uus voo järjekord, harjutused A ja B.
- `reference/spec-driven.html`, `reference/arendusviisid.html`: lingid 0028-le ja juhendile.
- `tasks/todo.md`: partii 20.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Katsetus: BUG-7 projektis on tagasi enne kinnitust (kood ja test puuduvad, plaan mustand). NAIDE-101 on spec-i staadiumis.
- `check_course.py`: PROBLEMS: 0 (28 õppetundi). Lingid: katkiseid 0. Brauseris 0028, juhend ja indeks korras.

---

# 2026-12-24 - Pileti lahendus: kolm teed, tulemuse jaotis, katsetatud näited

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Skill tegi ainult plaani, mitte lahendust.** Skill `ticket-plan` (versioon 3) valib tee ja teeb lahenduse. Kontekstipõhine ja bugi teed teevad muudatused ja testid. Spec-driven tee kirjutab spec-i ja peatub enne koodi. Vabas vormis sisend on lubatud.
2. **Tulemus ei olnud kirjas.** Plaani mallile lisatud jaotis `Tulemus`: otsus, failid, verify, käivitamine, küsimused.
3. **Näited olid käsitsi kirjutatud.** Nüüd on kaks katsetatud näidet sünteetilise projektiga (kaustas `trial-paevik`, ei ole kursuse kaustas):
   - BUG-7 (bugi): enne parandust `FAILED (failures=1)`, pärast `OK` (2 testi), ehitus läbis. Failid: `tests/test_paevik.py` (loodud), `src/paevik.py` (muudetud).
   - NAIDE-101 (uus funktsioon): skill kirjutas spec-i `docs/specs/paeviku-otsing.md` ja peatus. Kood ei ole tehtud, küsimused R4 ja R5 on lahti.
4. **Õppetund 0028 ja juhend** ümber kirjutatud kolme tee ja tulemuse järgi. Harjutus: bugi tee, spec-driven tee ja versioon.

## Otsus, mida tuleb kinnitada

- Kontekstipõhine ja bugi tee teevad koodi ilma eraldi kinnituseta, kui plaanis ei ole avatud `[küsi]` punkti. Staatus jääb `mustand`, valmis märgib inimene. Spec-driven teel kood ei teki enne spec-i kinnitust.

## Files Changed

- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: versioon 3.
- `templates/docs/plans/_template.md`: jaotis `Tulemus`.
- `templates/docs/plans/_naide-plaan.md`: NAIDE-101 näide (spec-driven, peatus).
- `templates/docs/tickets/_naide-bugi.md`, `templates/docs/plans/_naide-bugi-plaan.md`: BUG-7 näide (uus).
- `templates/README.md`: uued näideread, skillide kirjeldus.
- `reference/ticket-plan.html`: ümber kirjutatud (kolm teed, sisend, käivitamine, tulemus, näited).
- `lessons/0028-pilet-plaaniks.html`: ümber kirjutatud (harjutus A ja B, versioon).
- `tasks/todo.md`: partii 19.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Katsetus sünteetilise projektiga (3 faili, unittest, stdlib). Päris pileti katset ei ole, sest Jira-ühendus ei ole kasutusel.
- `check_course.py`: PROBLEMS: 0 (54 faili, 28 õppetundi). Lingid: katkiseid 0. Brauseris õppetund 0028 ja juhend: sticky riba, kviisid töötavad.

---

# 2026-12-24 - Pileti plaan: versioonid, käivitamine, õppetund 0028 ja näide

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Skill ei arvestanud versioonidega.** Lisatud reeglid: pileti versioon kasvab, kui AC või kommentaar muutub. Plaani versioon kasvab, kui pileti versioon muutub või plaani sisu muudetakse. Kinnitatud plaani muutus on uus versioon ja uus kinnitus (staatus läheb mustandiks). Mõlemad skillikoopiad on samad.
2. **Puudus käivitusjuhend.** Lisatud: Claude Code `/ticket-plan docs/tickets/<PILET>.md`, Copilot prompt. Juhendis samm-sammuline käivitus.
3. **Puudus näide ja õppetund.** Lisatud sünteetiline näidispilet `docs/tickets/_naide-pilet.md` (NAIDE-101, versioon 2) ja plaan `docs/plans/_naide-plaan.md` (versioon 2). Uus õppetund 0028 "Pilet plaaniks: ticket-plan praktikas": 3 kviisi, harjutus, allikad, edasi lugemiseks. Õppetund 0027 osutab nüüd 0028-le.
4. **Mallid versioonivälja.** Pileti mall: `Versioon: [N]` ja jaotis `Ajalugu`. Plaani mall: rida `Pilet: [PILETI-ID], pileti versioon: [N]`.

## Files Changed

- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: versioonid, käivitus.
- `templates/docs/tickets/_template.md`, `templates/docs/plans/_template.md`: versiooniväljad.
- `templates/docs/tickets/_naide-pilet.md`, `templates/docs/plans/_naide-plaan.md`: uued näited (sünteetilised).
- `templates/README.md`: näidete read (ära kopeeri).
- `lessons/0028-pilet-plaaniks.html`: uus õppetund.
- `lessons/0027-voordlus-ja-otsus.html`: järgmise õppetunni link.
- `reference/ticket-plan.html`: käivitamine, versioonid, näide, allikad.
- `index.html`, `assets/nav.js`, `NOTES.md`: 0028 lisatud (kaart, rühm 0019-0028, õppetundide loend, arv 28).
- `tasks/todo.md`: partii 18.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- `check_course.py`: PROBLEMS: 0 (54 faili, 28 õppetundi). Lingid: katkiseid 0. Kõik õppetunnid on indeksis ja järjekorras.
- Brauseris: õppetund 0028 ja juhend on sticky riba ja viidetega, kviisi vastus töötab.
- Päris pileti katse ei ole tehtud. Jira-ühendus vajab autentimist, mille kasutaja lükkas praegu edasi. Näidisplaan on kirjutatud käsitsi skilli reeglite järgi, mitte skilli käivitusena. Katse tuleb teha päris piletiga või proovipiletiga.

---

# 2026-12-24 - Pileti plaanimustand: skill, mall ja juhend

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Puudus viis, kuidas pilet (Jira) saab plaaniks automaatselt.** Lisatud skill `ticket-plan` (Claude ja Copilot), mall `docs/tickets/_template.md` ja juhend `reference/ticket-plan.html`. Skill teeb mustandi: arendusviis, agendid, AC-de verify. Ei muuda koodi ega kinnita plaani.
2. **Otsus eraldi agendi kohta.** Esialgu piisab skillist. Agent on mõistlik alles siis, kui pileti töötlus täidab põhivestluse konteksti või planeerimist tehakse paralleelselt.

## Files Changed

- `templates/docs/tickets/_template.md`: uus mall.
- `templates/claude/skills/ticket-plan/SKILL.md`, `templates/github/skills/ticket-plan/SKILL.md`: uued skillid (sama sisu).
- `reference/ticket-plan.html`: juhend (mõistlikkus, voog, otsustustabel, agendid, mida automaat ei tee, näide, kontroll).
- `templates/README.md`: kolm uut rida failide tabelis.
- `index.html`, `reference/arendusviisid.html`: lingid.
- `tasks/todo.md`: partii 17.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Otsus: mõistlik piiratud kujul. Automaat teeb mustandi, inimene kinnitab. Automaat ei loo AC-sid, mida pilet ei ütle, ja ei käivita muudatusi.
- Skill ei ole Jira-ühendusega testitud. Eeldab, et pilet on failis `docs/tickets/` või kopeeritud vestlusesse.
- `check_course.py`: PROBLEMS: 0. Lingid: katkiseid 0. Uus juhend on indeksis.

---

# 2026-12-24 - Sticky riba uutel lehtedel ja reegel selle kohta

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Uued lehed `arendusviisid` ja `viimased-muutused` ei laadinud sticky riba.** Lehtedel puudus `<script src="../assets/nav.js">`, seega puudus ülemine riba ja selle sisu (tagasi, pealkiri, viited). Lisatud enne `</body>`. Brauseris kontrollitud: riba on sticky, pealkiri ja 7 viidet nagu teistel referentsidel, JS-vigu ei ole.
2. **Viga ei olnud kontrollitud automaatselt.** `tools/check_course.py` kontrollib nüüd, et iga õppetund, referents ja `index.html` laadib `nav.js`. Enne parandust näitas kontroll 2 probleemi, pärast parandust 0.
3. **Reegel puudus.** Lisatud kursuse `CLAUDE.md`-sse: iga HTML leht laadib `style.css`, `kujundus.js` (head) ja `nav.js` (enne `</body>`). Uue lehe tegemisel kopeeri päis ja jalus olemasolevalt lehelt.

## Files Changed

- `reference/arendusviisid.html`, `reference/viimased-muutused.html`: `nav.js` lisatud.
- `tools/check_course.py`: uus kontroll `nav.js` olemasolu kohta.
- `CLAUDE.md`: reegel HTML lehtede koostisosade kohta.
- `tasks/todo.md`: partii 16.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- `check_course.py`: PROBLEMS: 0 (enne parandust 2, mis näitas, et kontroll töötab).
- Brauseri kontroll: mõlemal uuel lehel on `.ribanav` sticky, pealkiri ja viited. Lesson 0001 võrdluseks samamoodi.
- Lingid: katkiseid 0.

---

# 2026-12-24 - Copilot alias-tabel ühe allikana, mallide versioonid ja versioonireegel

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Copilot aliaste tabel oli kahes kohas erinev.** `agent-roles` lehel oli täielik tabel, `agendi-ja-skilli-formaat` lehel puudulik ja osaliselt vale (`execute` ainult `Bash`, `Agent` oli loetletud Copilot vastena). Kontrollitud GitHubi allikast (Copilot custom agents configuration, loetud 2026-12-24). Ühine tabel on nüüd formaat-lehel, roles-leht viitab sellele.
2. **10 agendi- ja skillimallil puudus versioon.** Lisatud `<!-- Versioon: 1.0, 2026-12-24 -->` (4 Claude agenti, 4 Copilot agenti, 2 `verify` skilli).
3. **Versioonireegel puudus.** Lisatud kursuse `CLAUDE.md`-sse: iga juhend, mall ja agendi- või skillifail kannab versiooni või kuupäeva.

## Otsused

- Kattuvad referentsid jäävad alles, sest igal on eri roll: `instruction-layers` (detail) ja `cross-tool-config-map` (ülevaade); `agent-roles` (rollid ja load) ja `agentide-komplektid` (kuidas valida); `long-task-harness` ja `session-hygiene` (mall või kontrollnimekiri) ning vastavad õppetunnid.
- Ainus tegelik duplikaat oli alias-tabel. Ühendatud.

## Files Changed

- `reference/agendi-ja-skilli-formaat.html`: alias-tabel parandatud ja täielik.
- `reference/agent-roles.html`: alias-tabel asendatud lingiga.
- `templates/claude/agents/{analyst,architect,sql,tester}.md`, `templates/github/agents/{analyst,architect,sql,tester}.agent.md`, `templates/{claude,github}/skills/verify/SKILL.md`: versioonimärge.
- `CLAUDE.md`: versioonireegel.
- `tasks/todo.md`: partii 15.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Õppetund 0001 kirjeldab sama mappingut (Bash → execute, Read → read, Grep/Glob → search, Edit/Write → edit, WebSearch/WebFetch → web, tundmatu nimi jäetakse välja). Vastab GitHubi lehele.
- `check_course.py`: PROBLEMS: 0. Lingid: katkiseid 0.

---

# 2026-12-24 - Kursuse läbivaatus: rühmapealkiri ja kuupäev

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Õppetundide 0017 ja 0018 rühm ei öelnud, et need on kontekstipõhised näited.** Rühma pealkiri "Harness, arendusvoog ja juhtimine" muudetud: "Pikad ülesanded, juhtimine ja kontekstipõhised näited: 0014 kuni 0018". Nii on selge, et 0022 ja 0026 on samad näited spec-kit'iga.
2. **Lehel `agentide-komplektid` puudus kuupäev.** Lisatud "Viimati uuendatud: 2026-12-24".

## Files Changed

- `index.html`: rühma pealkiri.
- `reference/agentide-komplektid.html`: kuupäev lede'i all.
- `tasks/todo.md`: partii 14.
- `HISTORY.md`.

## Result

- Läbivaatuse skript: 27 õppetundi järjekorras 0001 kuni 0027. Iga õppetund: järgmise õppetunni link õige, viide referentsile, "Edasi lugemiseks", lede ja callout, linkide numbrid vastavad sihtfailidele.
- Kõik õppetunnid ja referentsid on indeksist kättesaadavad. Lingid: katkiseid 0.
- Versioonid: kõigil õppetundidel ja referentsidel on kuupäev. Dokumendimallidel on "Versioon" või "Viimati uuendatud". Agendi- ja skillifailidel versiooni väli puudub (13 faili), see on otsus, mitte viga.
- Otsustamata: referentsid, mis kattuvad (`agent-roles` ja `agentide-komplektid`, `instruction-layers`, `cross-tool-config-map` ja `instructions-checklist`, `long-task-harness` ja õppetund 0014, `session-hygiene` ja õppetund 0008).
- `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Arendusviisid: võrdlustabelid ja millal mida, kursuse algusesse

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Kursuse algus ei võrrelnud arendusviise.** Võrdlus oli ainult lõpus (0027) ja spec-driven juhendis. Lisatud `reference/arendusviisid.html`: kolm viisi (prompt-põhine, kontekstipõhine, spec-driven) tabelitena. Plussid ja miinused, millal mida, ja kuidas viise kombineerida.
2. **Prompt-põhine (vibe coding) puudus algusest.** Lisatud esimese viisina.

## Files Changed

- `reference/arendusviisid.html`: uus leht, neli tabelit ja lühike kombineerimise osa.
- `index.html`: jaotise 1 esimene samm "Vali viis" linkib uuele lehele.
- `reference/spec-driven.html`: jaotise 3 lõpus viide uuele lehele.
- `tasks/todo.md`: partii 13.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Tabelite sisu on tuletatud juba olemasolevast kursusest ja loetud allikatest (Thoughtworks, Fowler, arXiv, Kiro). Uusi väiteid ei lisatud.
- Kontekstipõhise viisi kohta on märgitud, et see on kursuse kogemus, mitte mõõdetud tulemus.
- `check_course.py`: PROBLEMS: 0. Lingid: katkiseid 0.

---

# 2026-12-24 - Kursuse nähtav pealkiri: Agentidega arendamine: kontekst, spec ja kontroll

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Pealkiri "AI kontekstitehnika" katis ainult konteksti.** Kursus õpetab ka spec-driven arendust, rollijaotust ja kontrolli. Uus pealkiri: "Agentidega arendamine: kontekst, spec ja kontroll". Kolm kihti: kontekst (mida agent teab), spec (mida ehitatakse), kontroll (kuidas tulemust kontrollitakse).

## Files Changed

- `index.html`: `<title>` ja `<h1>`.
- `CLAUDE.md`: esimene rida.
- `tasks/todo.md`: pealkirja otsus märgitud tehtuks.
- `HISTORY.md`, `vaade/` (genereeritud).
- Kausta nime `ai-context-engineering` ega `MISSION.md` pealkirja ei muudetud.

## Result

- Ainus nähtav vana pealkiri oli `index.html` ja `CLAUDE.md`. Muud failid seda ei sisaldanud.
- `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Viimased muutused: kinnitatud Copilot ja Claude Code uuendused

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Kursusel ei olnud 2026. aasta tööriistade uuendusi.** Lisatud `reference/viimased-muutused.html`: kinnitatud punktid kuupäevaga (Copilot coding agent, Copilot CLI JetBrainsis, Agent Plugins 1.0, Claude Code routines, /goal, /code-review taustaagendina). Prognoosid on välja jäetud.
2. **Eelmise vastuse link oli vale.** /code-review taustaagendi kohta viitasin nädala 27 lehele, õige on nädal 30. Lehel on õige allikas.

## Files Changed

- `reference/viimased-muutused.html`: uus leht.
- `index.html`: link jaotisse "Tööriistad ja juhendid".
- `RESOURCES.md`: uus jaotis "Tööriistade uuendused (2026-12-24)".
- `NOTES.md`: referentside arv 24.
- `tasks/todo.md`: partii 12.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Kõik punktid kontrollitud algallikast (GitHubi blogi ja changelog, Claude Code What's new nädalad 16, 20, 30). Lehe allikad on märgitud punktide juures.
- Gartneri lehed andsid HTTP 403. Codex, Antigravity ja Cursor punktid jäeti välja, sest ainult aggregaatorid.
- `check_course.py`: PROBLEMS: 0. Lingid: katkiseid 0. Uus leht on `index.html` kaudu leitav.
- Kursuse pealkiri ("AI kontekstitehnika") on lahtine. Ootab kasutaja otsust.

---

# 2026-12-24 - Spec-driven juhend: Fowleri ja GitHubi allikad, tööriistade tasemerida

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Tööriistade tabelist puudus, millisel spec-tasemel iga tööriist on.** Lisatud rida "Spec-tase (Fowler)": spec-kit on spec-first (iga spec eraldi haru), Kiro peamiselt spec-first, Tessl spec-anchored ambitsiooniga.
2. **Liiga suure töö näide oli abstraktne.** Lisatud Kiro näide: väike bugi muudeti 4 user storyks ja 16 acceptance criteriaks, Fowleri "sledgehammer" tsitaat.
3. **Kaks avatud küsimust puudusid.** Lisatud "spec" kui sünonüüm sõnale "detailed prompt" (jaotis 1) ja funktsionaalse vs tehnilise spec eraldamine (jaotis 13).
4. **GitHubi enda juhend puudus allikate hulgast.** Lisatud GitHubi blogi (Den Delimarsky, 02.09.2025): spec-kit on "toolkit", mitte standard; töötab Copilot, Claude Code ja Gemini CLI-ga; neli faasi.

## Files Changed

- `reference/spec-driven.html`: jaotised 1, 7 (uus tabelirida), 9 (Kiro näide), 13 (kaks küsimust), allikad.
- `lessons/0021-spec-kit-labor.html`: allikarida lisab GitHubi blogi.
- `RESOURCES.md`: Fowleri kontrollikuupäev, uus GitHubi blogi kirje.
- `tasks/todo.md`: partii 11.
- `HISTORY.md`, `vaade/` (genereeritud).

## Result

- Fowleri artikkel loeti uuesti 2026-12-24 (agendi kaudu, sõnasõnalised tsitaadid ≤125 tähemärki). Sisu oli juba enamasti reference lehel; lisatud ainult puuduv.
- GitHubi blogi aadress on 301 ümbersuunamine blog.github.com-ile. RESOURCES-s on algne github.blog aadress.
- Kursuse teised "SDD guide" otsingutulemused (DEV, Taskade, AugmentCode jt) ei ole primaarallikad ja jäeti välja. Taskade lehe "150 000 tärni" ja "Spec Kit 1.0" väited ei ole kinnitatud.
- `check_course.py`: PROBLEMS: 0.
- Lingid: katkiseid 0.

---

# 2026-12-24 - Spec-kit: GitHubi oma tööriist ja Copilot-tee märkus 0021-s

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Lessonis 0021 ei öeldud, miks spec-kit sobib Copilot-teele.** Lisatud lõik: README näited kasutavad GitHub Copilot'i, seega on see Copilot-teel kõige otsesem valik. GitHub nimetab seda toolkit'iks, mitte standardiks. "Standard" ei ole kinnitatud, seda sõna kursuses ei kasutata.

## Files Changed

- `lessons/0021-spec-kit-labor.html`: jaotise 1 lõpp, kolm lauset.
- `tasks/todo.md`: partii 10.
- `HISTORY.md`: see kirje.

## Result

- Allikas kontrollitud 2026-12-24: github/spec-kit (owner github, MIT, README: "open source toolkit", näited kasutavad Copilot'i). Viimane release 1.5.1 (2026-12-15).
- Fowleri artikli lauseid ("Spec-kit is GitHub's version of SDD") ei lisatud, sest see lause ei ole meie loetud allikas.
- `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Missiooni muutmise kinnitusreegel kursuse CLAUDE.md-sse

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Reegel kadus koos learning-records/0002-ga.** Reegel "enne missiooni muutmist küsi kasutajalt" oli ainult kaustas, mis eemaldati. Lisatud kursuse `CLAUDE.md`-sse ühe reeglina.

## Files Changed

- `CLAUDE.md`: uus rida "Enne `MISSION.md` muutmist küsi kasutajalt kinnitust."
- `tasks/todo.md`: partii 9 viimane punkt märgitud tehtuks.
- `vaade/CLAUDE.html`: genereeritud.

## Result

- `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Lõppkontroll: 0025 käsk, 0027 Fowleri lause, drafts ja learning-records kursusest välja

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **0025: kaks vastuolulist käsku.** Lõigu algus andis käsu `specify workflow run verify-gate.yml`, järgmine lause aga `workflows/verify-gate.yml`. Jäi ainult suhteline tee, mis on testitud (run `fa2fcd26`, completed).
2. **0027: ebaselge lause "kahe kolmest tööriistast".** Asendatud Fowleri artikli (15.10.2025) sisulise parafraasiga: kolmest proovitud tööriistast kahe puhul oli olemasoleva koodi sisseviimine veel rohkem tööd. Allikas loetud 2026-12-24: martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html.
3. **0015 ja 0016: harjutuse lõpulause viitas kaustale, mida kursus ei sisalda.** "tee kirje `learning-records/` kausta" asendatud lausega "kirjuta selle tulemus oma projekti `HISTORY.md`-sse". Kaust ei olnud registris ega kursuse failides.
4. **Privaatsed tööprojektide nimed kursuse kaustas.** `drafts/` ja `learning-records/` sisaldasid tööprojektide nimesid ja isikliku seadistuse kirjeldust. Kumbagi ei olnud registris ja lessonid neile ei viidanud (v.a punkt 3).

## Files Changed

- `lessons/0025-spec-kit-workflow.html`: käsu lõik, ainult suhteline tee.
- `lessons/0027-voordlus-ja-otsus.html`: Brownfield-punkt, Fowleri parafraas.
- `lessons/0015-arendusvoog-ja-sisseviimine.html`, `lessons/0016-lead-ja-failid.html`: harjutuse lõpulause.
- `drafts/` ja `learning-records/`: liigutatud kursuse kaustast Prügikasti (`~/.Trash/ai-context-engineering-drafts-2026-12-24`, `~/.Trash/ai-context-engineering-learning-records-2026-12-24`). Taastamiseks liiguta tagasi.
- `NOTES.md`: avatud punktid 1 ja 2 (0025, 0027) eemaldatud, ülejäänud nummerdus uuendatud.
- `tasks/todo.md`: partii 9.
- `vaade/HISTORY.html`: genereeritud.

## Result

- `drafts/` mallid on juba projektidesse kopeeritud. Projektispetsiifilised küsimused on alles projektide enda failides, mitte kursuses.
- `learning-records/0002` reegel "enne missiooni muutmist küsi kasutajalt" ei ole kursuse failides. Kui see reegel jääb kehtima, tuleb see lisada `CLAUDE.md`-sse.
- Kontrollid: `check_course.py` ja linkikontroll (tulemus allpool).

---

# 2026-12-24 - Sõltuvuste reegel mallidesse ja dependency-review näidisskill

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Mallidel puudus reegel sõltuvuste ja turvaalertide kohta.** Lisatud kaks rida (sõltuvuste uuendamine ainult küsimise ja ühilduvuse kontrolliga, turvaalert eraldi muudatusena) mallidesse `copilot-instructions.md`, `AGENTS.md` ja `CLAUDE.md`. Ühilduvuse viide: `docs/stack.md`.
2. **Turvaalertide läbivaatuse protsess oli juhendis liiga pikk.** Protsess kolis näidisskilli `dependency-review`, mis on mõlemas skillikaustas (`claude/skills/`, `github/skills/`), vastavalt verify-skillile. Juhend viitab skillile.

## Files Changed

- `templates/copilot-instructions.md`, `templates/AGENTS.md`, `templates/CLAUDE.md`: kaks rida reeglitesse.
- `templates/claude/skills/dependency-review/SKILL.md`, `templates/github/skills/dependency-review/SKILL.md`: uued näidisskillid. Käsud on `[TÄIDA]` kohtadel.
- `templates/README.md`: skillide read failide tabelis.
- `vaade/*` (genereeritud).

## Result

- `check_course.py`: PROBLEMS: 0. Lingid: 1303, katkiseid 0.
- Skill ei ole kontrollitud päris Dependabot ega Trivy keskkonnas. Käsud on mallis kohatäited.

---

# 2026-12-24 - Copilot juhend: copilot-instructions.md vaikimisi, AGENTS.md valikuline

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Faililoend pakkus kahte Copilot faili valikuna ilma vaikimisi valikuta.** Allikad (GitHub Docs custom instructions support, 2026-12-24): instruktsioonifaili ei nõuta. `copilot-instructions.md` loetakse GitHub.com Chatis, kõigis IDE-des, CLI-s ja agentides. `AGENTS.md` ei loeta GitHub.com Chatis ega Visual Studio, JetBrains, Xcode ja Eclipse chatis. Lahendus: vaikimisi `copilot-instructions.md`, `AGENTS.md` ainult siis, kui vajad CLI-d või teisi tööriistu, mis seda loevad.
2. **Lesson 0003 ei selgitanud kahe faili suhet.** Lisatud lõik: kumbagi ei ole kohustuslik, mõlema kasutamisel saadetakse kõik Copilotile, seega ära dubleeri.

## Files Changed

- `templates/README.md`: failide tabel ja kopeerimisjuhised (copilot-instructions.md vaikimisi).
- `lessons/0003-konteksti-eelarve.html`: Copilot-failide lõik ja allikas.
- `vaade/*` (genereeritud).

## Result

- `check_course.py`: PROBLEMS: 0. Lingid: 1281, katkiseid 0.

---

# 2026-12-24 - Copilot juhendi mall (copilot-instructions.md) ja faililoend

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Puudus mall repo-wide Copilot juhendile.** Lisatud `templates/copilot-instructions.md`. Kopeeritakse `.github/copilot-instructions.md`-ks. Sisu: lühikesed iseseisvad laused, ehitus- ja testikäsud, kataloogid, kodeerimisreeglid, töö piir, piirangud. Ülesandespetsiifilist juttu ega välisviiteid ei ole.
2. **Faililoendis (templates/README.md) ei olnud uut faili.** Lisatud tabelirida ja kopeerimisjuhised tööprojekti ja koduprojekti jaotisse. Märgitud: vali üks, kas `AGENTS.md` või `copilot-instructions.md`, ära hoia mõlemat eri sisuga.

## Files Changed

- `templates/copilot-instructions.md`: uus mall.
- `templates/README.md`: failide tabel ja kopeerimisjuhised.
- `vaade/*` (genereeritud, sh register ja mallivaade).

## Result

- `check_course.py`: PROBLEMS: 0. Lingid: 1277, katkiseid 0. Mallis ei ole pikki kriipse.
- Malli vaade ja register on genereeritud (`vaade/templates/copilot-instructions.html`), README link viitab sellele.

---

# 2026-12-24 - CLAUDE.md ja copilot-instructions.md sisu, NOTES.md koristus

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Puudus selgitus, mis kuulub CLAUDE.md-sse ja copilot-instructions.md-sse.** Lessonisse 0003 lisati jaotis "Mis kuulub CLAUDE.md-sse ja copilot-instructions.md-sse": kuhu kuulub, mis ei kuulu, kaks näidet, path-specific näide, "mis on uuemal ajal muutunud". Allikad: Claude Code memory ja GitHub Docs custom instructions, loetud 2026-12-24.
2. **NOTES.md oli vananenud töölogi.** Eemaldatud: build-plaan 0001-0014, kolm "Staatus" jaotist, Preferences (dubleeris CLAUDE.md-d), projektiosa. Alles jäi "Jätkupunktid" praeguse seisuga. Avalehe NOTES-link ja md-registri kirje eemaldati.
3. **Projektide viited.** CLAUDE.md, RESOURCES.md ja HISTORY.md üldistatud ("oma repo", "projekt A/B/C").
4. **CLAUDE.md reegel:** lessonite väited kontrollitakse elavast allikast ja allika nimi ning kuupäev märgitakse.

## Files Changed

- `lessons/0003-konteksti-eelarve.html`: uus jaotis ja allikad.
- `NOTES.md`: ainult "Jätkupunktid".
- `CLAUDE.md`, `RESOURCES.md`, `HISTORY.md`: viited üldistatud.
- `index.html`: NOTES-link eemaldatud.
- `tools/md_vaade.py`: NOTES ei ole registris. `vaade/NOTES.html` eemaldatud.

## Result

- `check_course.py`: PROBLEMS: 0. Katkiseid linke ei ole.
- Kursuse sisus ei ole projektinimesid.

---

# 2026-12-24 - Md-failide ja juhendite ülevaade: keel, versioonid, nimed

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **MISSION.md oli inglise keeles.** Kursuse reegel nõuab eesti keelt. Tõlgitud, struktuur säilis.
2. **NOTES.md "Jätkupunktid" oli vananenud.** Ütles 14 õppetundi ja avatud punktid 3-6, mis on tehtud. Plokk kirjutati praeguse seisuga. Vanad "Staatus" jaotised ja Oma repo-osa jäid alles (vt avatud punkt 6).
3. **CLAUDE.md viide** "avatud punktid 3 kuni 6" asendatud viitega "praegune seis ja avatud punktid".
4. **Tööprojektide nimed.** Lessonis 0010 ja referentsis sync-checklist asendatud üldiste nimedega (projekt A/B, vanad projektid), nagu lessonites 0001, 0002 juba oli. Viktoriini distraktor kohandatud.
5. **LEAD.md handover.** `tasks/todo.md` kirjutatakse üle töö alguses, `docs/handover.md` töö lõpus. Vastab mallile ja README-le.

## Files Changed

- `MISSION.md`: tõlge eesti keelde.
- `NOTES.md`: jätkupunktide plokk.
- `CLAUDE.md`: üks lause.
- `lessons/0011-uhtlus-projektides.html`, `reference/sync-checklist.html`: nimed üldistatud.
- `templates/docs/lead/LEAD.md`: handover-rida.
- `vaade/*` (genereeritud).

## Result

- `check_course.py`: PROBLEMS: 0. Lingid: 1277, katkiseid 0.
- Versioonimine kontrollitud: LEAD.md (versioon 1.1.0), plaanid, specid, migratsioon, stack ja ADR mallides on versioon.

---

# 2026-12-24 - Agentide arvud (0006) ja index: lause eemaldatud

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **0006 arvud ei olnud kokkuvõtlikud.** Lause "viis agenti ... ja kuus agenti ... Üheksa ülejäänud" eeldas kogusummat, mida ei öeldud. Lahendus: "Meie repos on kokku 20 agenti. Skript sünkroniseerib Copilotile 11". Kontroll: 5 + 6 = 11, 11 + 9 = 20; kooskõla õppetundidega 0001 (pärast parandust 11) ja 0010 (enne parandust 20).
2. **Index: üleliigne lause.** "Serverit ega localhost-porti ei ole vaja." eemaldatud avalehe alustamise juhendist.

## Files Changed

- `lessons/0006-rollid-ja-load.html`: arvude lause.
- `index.html`: üks `<li>` ilma lisalauseta.
- `tasks/todo.md`: lahtiste punktide olek.

## Result

- `check_course.py`: PROBLEMS: 0. Lingid: 1275, katkiseid 0.

---

# 2026-12-24 - 27 õppetunni keeleline ülevaade ja selgitused

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Ebaselged lauseid.** Mitmes lessonis oli lause kaudne või grammatiliselt katkine, nt "Reegel vales failis kehtib valesti laia või kitsa ulatusega" (0002), "Vastu aitab kirjalik spec" (0004), "kiirenes ... kell 27%" (0012), "Kui lisab ülesandeid" (0023). Need kirjutati selgemaks, sisu jäi samaks.
2. **Vale pealkiri.** 0003 jaotis "Kolm küsimust" sisaldas kahte küsimust. Pealkiri on nüüd "Kaks küsimust".
3. **Vale viide.** 0021 "Sama reegel kehtib uue projekti kohta" viitas olemasoleva koodi lessonile (0023). Nüüd 0022.
4. **Lühendid ja mõisted.** Strangler-muster (0018, 0026) ja MDD (0027) said lahtikirjutuse. Roster-agent (0006) seostati nimekirjaga `.claude/roster`.
5. **Kõnekeel.** "sünki" asendatud sõnaga "sünkroonimist" (0010, sh viktoriin).
6. **Järgmise õppetunni rida.** Lessonites 0013-0026 oli "Järgmine:", 0001-0012 "Järgmine õppetund:". Nüüd ühtne.
7. **Viitelause 0015.** "Vt ..." asendatud sõnaga "Lugemiseks:", "git status" lause täpsustatud.
8. **Täpsustused** kaudsete sõnastuste kohta: 0009, 0010, 0011, 0016, 0024. 0027 lause ümber sõnastatud ja "te"-vorm ühtlustatud "sina"-vormiga.

## Files Changed

- `lessons/*.html`: 19 faili sisulise tekstimuudatusega (lausete täpsustus, pealkiri, viited). Lisaks järgmise õppetunni rida ühtlustatud 14 failis (0013-0026). Iga muudatus on lause tasemel.
- `tasks/todo.md`: Partii 8 plaan ja staatus.

## Result

- `check_course.py`: PROBLEMS: 0. Lingid: 1275, katkiseid 0. Kriipsud: 0.
- estnltk spell_check: 763 õ/ä/ö/ü sõnaga nimekiri, tõelisi kirjavigu ei leitud.
- estnltk check_translationese: kõik 27 lessoni proosa, tõlkekeele tunnuseid ei leitud.
- Käsitsi lugemine: kõik 27 lessonit.

## Technical Details

- Ülevaade tehti kolmes etapis: proosa ekstraheerimine (ilma tabelite, koodi ja kviisideta), estnltk, käsitsi lugemine.
- Sisu, numbrid, allikad ja kviisid ei muutunud. Muudatused on lause tasemel.

---

# 2026-12-24 - Kursuse ülevaatus: järjekord, pealkirjad, lingid

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Avalehe rühmad ei olnud loogilised.** "Rollid, load ja mõõtmine" sisaldas pikki ülesandeid (0014), mis kuuluvad arendusvoo juurde. Lahendus: 0014 viidi rühma "Harness, arendusvoog ja juhtimine", rühm 0006-0013 nimetati "Rollid, mudel, load ja mõõtmine".
2. **Avalehe pealkirjad ei vastanud referentside H1-dele.** Lahendus: lingitekstid võeti H1-st.
3. **"Kõik referentsid" oli järjestamata ja ebatäielik** (põhilised olid eraldi). Lahendus: "Muud referentsid", rühmitatud kolmeks.
4. **Referentsilehed algasid allikaloendiga.** Lahendus: igal lehel kirjelduse lause, allikad eraldi lõigus (`class="allikas"`), sisu muutmata.
5. **0021 viitas valesti.** "Sama reegel kehtib uue projekti kohta" viitas 0023-le (olemasolev kood). Nüüd 0022 (tühi projekt).
6. **Juurdokumendid ja jaotised.** "Kursuse dokumendid" on enne "Kontrolli".
7. **Agendirollid ei olnud lingitud.** Rollinimed `reference/agent-roles.html` ja `reference/agentide-komplektid.html` viivad failide vaadetele (Claude ja Copilot).

## Files Changed

- `index.html`: rühmad, pealkirjad, jaotised 4, 6, 7.
- `reference/*.html` (16 lehte): lede ja `allikas`-lõik.
- `reference/agent-roles.html`, `reference/agentide-komplektid.html`: rollinimed lingiks.
- `lessons/0021-spec-kit-labor.html`: viide 0022.
- `vaade/*` (genereeritud).

## Result

- Lingid: 1275, katkiseid 0. Kõik 94 HTML-lehte on indeksist kättesaadavad. `check_course.py`: PROBLEMS: 0.
- Headless Chromium: avalehel 27 kaarti 4 rühmas, referentsi bar ja allikad töötavad, 0021 viide avaneb 0022-le. Konsooli vigu ei ole.
- Versioneerimine: olemas mallides (LEAD, plaan, spec, ADR, stack) ja õppetundides. Ühtsust (versiooninumbrite kooskõla) ei ole eraldi kontrollitud.

---

# 2026-12-24 - Kõik HTML-lehed on viidatud ja mõttega lingitud

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Osa agendifaile oli leitav ainult registrist.** `templates/README.md` grupeeris 8 Claude ja 8 Copilot agendi rea `{analyst,architect,...}` alla. Brace-kirjutis ei ole link, seega need 16 lehte olid ainult `vaade/index.html` registris. Lahendus: 16 eraldi rida, igaühel kirjeldus ja link.
2. **Juurdokumendid polnud kursusest avatavad.** `MISSION.md`, `RESOURCES.md`, `NOTES.md`, `CLAUDE.md` ja `HISTORY.md` olid viidatud ainult registrist. Lahendus: indeksi jaotis 7 "Kursuse dokumendid" koos kirjeldusega.

## Files Changed

- `templates/README.md`: brace-rida asendatud 16 reaga (`claude/agents/*.md`, `github/agents/*.agent.md`).
- `index.html`: uus jaotis 7 "Kursuse dokumendid".
- `vaade/*` (genereeritud, 42 md-faili).

## Result

- Kõik 94 HTML-lehte on indeksist kättesaadavad ja igaühele viib vähemalt üks link (kontrollitud lingigraafiga).
- Lingid: 1222, katkiseid 0. `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Sticky riba igal lehel: pealkiri, viited ja tagasi

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Ülariba oli ainult õppetundides.** Referentslehed, indeks, mallid ja md-vaated ei laadinud `assets/nav.js`-i, seega puudusid pealkiri, viited ja tagasi-nupp (nt `reference/agendi-ja-skilli-formaat.html`). Lahendus: `nav.js` laetakse kõigil lehtedel ja joonistab ülariba.
2. **Tagasi-nupp puudus.** "← Tagasi" kasutab `history.back()`-i, kui eelmine leht on olemas. Otse avatud lehel viib indeksisse.

## Files Changed

- `assets/nav.js`: kirjutatud ümber. Riba igal lehel: "← Tagasi", lehe pealkiri, "Failid", "Viited". Õppetunnil lisaks eelmine/järgmine, valik ja edenemine.
- `assets/style.css`: `.ribanav-tagasi`, `.ribanav-pealkiri`.
- `index.html`, `reference/*.html` (23): `nav.js` script. Vana "Markdown-failid" lõik referentsidest eemaldatud, riba "Failid" asendab seda.
- `lessons/*.html`, `reference/*.html`: laevad `nav.js`-i.
- `tools/md_vaade.py`: md-vaate mall ja register laadivad `nav.js`.
- `vaade/*` (genereeritud).

## Result

- Headless Chromium: riba on olemas indeksis, referentsis, õppetunnis, mallis, registris ja md-vaates. Pealkiri kuvatakse. "← Tagasi" referentsist viib indeksisse. Viidete menüü link viib õigesse lehte. Õppetunni valik töötab. Konsooli vigu ei ole.
- `check_course.py`: PROBLEMS: 0. Lingid: 94 html-faili, 1199 linki, 0 katkist.

## Technical Details

- `juur` (kausta algus) loetakse skripti `src`-atribuudist, seega sama fail töötab igast alamkaustast.
- Viited: põhilised referentsid on alati, õppetunnil lisaks "Edasi lugemiseks". Menüü sulgub klõpsuga väljaspool või Escape'iga.

---

# 2026-12-24 - Markdown-failide register ja link igalt lehelt

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Projekti md-failid polnud kuskil koondatud.** `tools/md_vaade.py` genereerib nüüd `vaade/index.html`: register, kus on kõik 42 md-faili pealkirjaga ja lingiga vaatele.
2. **Register oli leitav ainult osadest lehtedest.** Link on nüüd indeksis (jaotis 5), igas referentslehes, õppetunni ribal ("Failid"), iga md-vaate päises ja registris endas.

## Files Changed

- `tools/md_vaade.py`: `kataloog_leht()`, md-vaate päises link registrisse.
- `assets/nav.js`: "Failid" link ribal.
- `index.html`, `reference/*.html` (23): link registrisse.
- `vaade/index.html` (genereeritud).

## Result

- Headless Chromium: indeks → register → vaade, referents → register, õppetunni riba → register, md-vaade → register. Konsooli vigu ei ole.
- Kõik lingid lahenevad: 1005 kursuses, `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - ADR mall ja migratsiooni spec kohaga

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **ADR mall puudus.** Lisatud `templates/docs/decisions/_template.md`: kontekst, otsus, alternatiivid, tagajärjed, seotud. Kinnitatud ADR-i ei muudeta, uus otsus asendab vana. README tabelis on rida ja "Tekib töö käigus" viitab mallile.
2. **Migratsiooni spec asukoht oli vastuoluline.** Kontekstivariandis (0018) on migratsioon plaanis: `docs/plans/_template.md`, faasid plaani sees. Spec-variandis (0026) on `docs/specs/migratsioon-template.md`. Lesson 0018 viitab nüüd mõlemale õigesti.

## Files Changed

- `templates/docs/decisions/_template.md` (uus).
- `templates/README.md`: ADR mall tabelis; "Tekib töö käigus" viitab mallile.
- `lessons/0018-kontekst-suur-migratsioon.html`: plaani mall, viide spec-variandile 0026.
- `vaade/`: genereeritud, 42 lehte.

## Result

- `check_course.py`: PROBLEMS: 0. Kõik lingid lahenevad, pikki kriipse ei ole.

---

# 2026-12-24 - Mallide README: mis kopeeritakse ja mis tekib töö käigus

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Ei olnud näha, mis kopeeritakse ja mis tekib töö käigus.** README kopeeris kaustu tervikuna (`docs/`), seega tuli kaasa näidisfail. Nüüd on igal failil veerg "Kuidas": kopeeri ja täida, kopeeri, kopeeri mallina, töö käigus muutub, ära kopeeri. Kopeerimise nimekirjad on failide kaupa.
2. **Tekkivad failid on eraldi jaos:** plaanid, specid ja ADR-id.

## Files Changed

- `templates/README.md`: veerg "Kuidas", failide kaupa nimekirjad, jaotis "Tekib töö käigus".
- `vaade/`: genereeritud uuesti.

## Result

- `check_course.py`: PROBLEMS: 0. README-s pikki kriipse ei ole.

## Avatud

- `docs/decisions/` (ADR) mall puudub. Vajalik, sest ADR-e viidatakse stack- ja migratsioonimallides.
- Õppetund 0018 ütleb migratsiooni spec'i "plaani kausta", README ütleb `docs/specs/`. Üks neist tuleb valida.

---

# 2026-12-24 - Todo ja plaani päis md-vaates eraldi ridadel

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Todo päis renderdus ühel real.** Markdown ühendas read ühte lõiku. `templates/tasks/todo.md` päis on nüüd loetelu (Ülesanne, Spec, Alustatud). Plaani mallis on päis ja "Muudatused" eraldi lõikudes.
2. **Mallide muu kontroll:** otsisin teisi järjestikuseid `Võti: väärtus` ridu ja ei leidnud ühtegi muud.

## Files Changed

- `templates/tasks/todo.md`: päis loetelu.
- `templates/docs/plans/_template.md`: tühi rida päise ja muudatuste vahel.
- `vaade/`: genereeritud uuesti, 41 lehte.

## Result

- Headless Chromium: todo vaates 3 loetelu punkti; `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Ülevaatuse ettepanekud rakendatud

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Indeksi rühmade nimed ei vastanud sisule.** Nüüd on neli plokki: Juhendid ja plaan 0001 kuni 0005; Rollid, load ja mõõtmine 0006 kuni 0014; Arendusvoog ja juhtimine 0015 kuni 0018; Spec-driven arendus 0019 kuni 0027.
2. **"Viited" ja "Allikad" olid segased.** Õppetundides on jaotis nüüd "Edasi lugemiseks" (sisemised lingid) ja "Allikad" (väliste allikate loend). Sticky riba paneelil on sama pealkiri. Id `viited` säilis.
3. **Isiklikud repo nimed.** `~/sinu-projekt` on `~/sinu-projekt`, "minu repo" on "minu repo" õppetundides, viidetes ja referentsides. Katse arvud jäid samaks. Sünkrooni kontrolli käsus on nüüd `<projekti-nimi>` koht.

## Files Changed

- `index.html`: 4 rühma, 27 kaarti.
- `lessons/*.html` (27): jaotis "Viited" → "Edasi lugemiseks".
- `lessons/0001`, `0002`, `0010`; `reference/instruction-layers.html`, `permissions.html`, `sync-checklist.html`: repo nimed üldiseks.
- `assets/nav.js`: paneeli pealkiri.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium: indeksil 4 plokki ja 27 kaarti; õppetunni menüü pealkiri "Edasi lugemiseks"; konsooli vigu ei ole.
- Õppetunni 0011 harjutus jäi otsustamata (sinu otsus).

---

# 2026-12-24 - Kursuse ülevaatus: pealkirjad ühtlaks

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Indeksi kaartide pealkirjad erinesid õppetundide pealkirjadest** (8 õppetundi: 0001, 0002, 0003, 0011, 0012, 0013, 0014, 0021). Indeks ja ribal olev valik kasutavad nüüd õppetunni H1 pealkirja.

## Files Changed

- `index.html`: 8 kaardi pealkirja.
- `assets/nav.js`: õppetundide pealkirjad ribal.

## Result

- Ülevaade: 27 õppetundi, igal 3 kviisi, callout ja harjutus (0011 tahtlikult ilma), Järgmine-ahel 0001 kuni 0027 korras, kõik 23 referentsi on indeksis, ükski ei ole orfaan.
- `check_course.py`: PROBLEMS: 0.
- Ettepanekud (rühmade nimed, Viited/Allikad, isiklikud viited, 0011 harjutus) ootavad otsust.

---

# 2026-12-24 - Lead juhend 1.1.0: Gitis versioneerimine ja plaanide nimed

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Ei olnud selge, mis üle kirjutatakse ja mis Gitis.** `docs/lead/LEAD.md` ütleb nüüd: todo ja handover kirjutatakse üle, ajalugu on Gitis, iga töö on üks commit (`lead v<versioon>`). Kinnitatud plaani muudetakse uue versiooniga.
2. **Lugemise samm 1 oli ebamäärane** ("sobiv plaan"). Nüüd on plaan täpselt see fail, mida osutab todo rida `Spec:`. Plaanide nimi on `AAAA-KK-PP-lühinimi.md`.

## Files Changed

- `templates/docs/lead/LEAD.md`: versioon 1.0.0 → 1.1.0. Lisatud "Mis on Gitis ja mis üle kirjutatakse". Samm 1 täpsustatud.
- `templates/docs/plans/_template.md`: päis (fail, kuupäev, versioon, staatus, muudatused).
- `templates/tasks/todo.md`: märkus üle kirjutamise kohta, `Spec:` rida nime mallina.
- `templates/docs/handover.md`: märkus üle kirjutamise kohta.
- `reference/lead-ja-juhtimine.html`: versiooninumber eemaldatud tekstist (väli on päises).
- `vaade/`: genereeritud uuesti, 41 lehte.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Md-vaates on LEAD päises `versioon: 1.1.0`. Lingid lahenevad.

---

# 2026-12-24 - Kursuse juurefailid md-vaates, html-viited lingiks

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Kursuse juurefailid (NOTES, MISSION, RESOURCES, CLAUDE, HISTORY) puudusid md-vaatest.** Nüüd on need `vaade/` all. Nende tekstis olevad html-lehtede nimed (nt `reference/glossary.html`) on lingid, mis avavad lehe.

## Files Changed

- `tools/md_vaade.py`: `ALLIKAS` lisab juurefailid. Uus `html_lingid()` muudab olemasolevad `.html` nimed lingiks.
- `vaade/`: genereeritud, 41 lehte.

## Result

- `check_course.py`: PROBLEMS: 0.
- 349 linki vaadetes ja indeksis lahenevad.
- Headless Chromium: `vaade/NOTES.html` sisaldab 14 html-linki. Klõps avab sihtlehe.

---

# 2026-12-24 - Md-nimed koodiplokis ja mallide juurest lingiks

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Md-nimed koodiplokis (nt YAML päis) ei olnud lingid.** `tools/md_vaade.py` lisab koodiplokkidesse md-lingid. Lisaks otsitakse md-nimesid nüüd ka mallide juurest (`templates/`), nii et `docs/lead/LEAD.md` viidatud agendifailides avaneb.
2. **`.github/` ja `.claude/` viited** kaardistatakse mallide kaustadele.

## Files Changed

- `tools/md_vaade.py`: uus `md_sihtkoht()`, `pre_lingid()`. `koodi_lingid()` kasutab `md_sihtkoht()`.
- `vaade/`: genereeritud uuesti, 36 lehte (kursus), 10 lehte (teine projekt).

## Result

- Headless Chromium: `lead.html` päises `docs/lead/LEAD.md` on link ja avab md-vaate.
- Kõik lingid vaadetes lahenevad: kursus 130, teine projekt 53.
- Md-allikates html-viiteid ei ole (templates). Kursuse juurefailid (NOTES.md jt) viitavad html-idele, aga neid vaates ei ole.

---

# 2026-12-24 - YAML päis md-vaates koodiplokina

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Agendifailide päis oli md-vaates ühel real.** YAML päis (`---` ... `---`) renderdus Markdowni lõiguna, nii et `name`, `description`, `tools` ja `model` jooksid kokku. `tools/md_vaade.py` näitab päist nüüd koodiplokina, iga väli omal real. Md-allikat ei muudetud.

## Files Changed

- `tools/md_vaade.py`: lisatud `frontmatter_koodiks()`.
- `assets/style.css`: `pre code.language-yaml` rida murdub, pikk `description` ei jookse ekraanilt välja.
- `vaade/`: genereeritud uuesti, 36 lehte. Päisega failid: 25 (agendid, skillid, `docs/lead/LEAD.md`).

## Result

- Headless Chromium: `vaade/templates/claude/agents/lead.html`: päis on 5 rida (`name`, `description`, `tools`, `model`), kuvatud koodiplokina. Konsooli vigu ei ole.
- `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Failinimed md-vaates klikitavaks

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Mallide md-vaates tabeli failinimed ei olnud lingid.** Näiteks `claude/agents/lead.md` oli ainult kood. `tools/md_vaade.py` muudab nüüd `<code>fail.md</code>` lingiks, kui fail on samas vaates. Md-allikaid ei muudetud, mallid jäävad kopeerimiseks samaks.

## Files Changed

- `tools/md_vaade.py`: lisatud `koodi_lingid()`. Käivitub pärast linkide ümberkirjutamist.
- `vaade/`: genereeritud uuesti, 36 lehte. 27 linki `templates/README.md` vaates.

## Result

- Headless Chromium: README vaate tabelis 19 failinime on lingid. Link `claude/agents/lead.md` avab vaate.
- Kõik linkid `vaade/` lehtedel lahenevad (103 linki). `check_course.py`: PROBLEMS: 0.

---

# 2026-12-24 - Mallide viited ja markdown-vaate lingid

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Mallide README ei vastanud failidele.** Lisatud näidisfail `docs/specs/_naide-paeviku-otsing.md` ja keeld see kopeerida. Komplekt C read lisatud tabelisse.
2. **Rollide loend õppetunnis ja kaardil oli vana.** Õppetund 0006 nimetas viis rolli. Nüüd: kolm põhirolli mallides plus komplekt C. Kaardi "Rollid meie repos" asemel "Rollid mallides", lisatud implementer, analyst, backend, frontend, sql ja optimizer.
3. **Markdown-failide nimed ei olnud klikitavad.** Kõik `<code>` nimed, mis vastavad templates-failidele, on nüüd lingid meie md-vaatele (123 linki 29 lehel).

## Files Changed

- `vaade/`: genereeritud uuesti, 36 lehte (sh 16 uut agendifaili).
- `templates/README.md`: näidisfail, komplekt C read.
- `lessons/0006-rollid-ja-load.html`: rollide lõik ja viide komplektide lehele.
- `reference/agent-roles.html`: tabel ja pealkiri.
- `index.html`, `lessons/*.html`, `reference/*.html`: md-nimede lingid.

## Result

- `tools/check_course.py`: PROBLEMS: 0. Kõik lingid lahenevad.
- Headless Chromium: link `AGENTS.md` lehelt 0017 avab md-vaate, link `RESOURCES.md` teises projektis avab vaate. Konsooli vigu ei ole.

---

# 2026-12-24 - Komplekt C agendifailid mallides

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Komplekt C oli ainult kirjeldus.** Lisatud 16 agendifaili: analyst, architect, backend, frontend, sql, tester, security, optimizer. Igaühel on Claude (`.md`) ja Copilot (`.agent.md`) versioon. Tööriistad vastavad `reference/agent-roles.html` tabelile.

## Files Changed

- `templates/claude/agents/` ja `templates/github/agents/`: 16 uut faili (8 rolli × 2 tööriist). Backend, frontend, sql, tester ja optimizer töötavad `isolation: worktree` režiimis Claude versioonis. Kataloogid, testikäsud ja mõõtmiskäsud on `[TÄIDA]` kohad.
- `templates/README.md`: failitabel ja rida komplekt C kohta.
- `reference/agentide-komplektid.html`: staatus uuendatud.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- 16 agendifaili: nimi vastab failinimele, frontmatter on olemas, pikki kriipse ei ole.
- Lingid lahenevad.
- Katsetamata: agendid ei ole veel reaalses projektis proovitud. Iga roll tuleb enne kasutamist üle vaadata.

---

# 2026-12-24 - Agentide komplektid ja näited

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Kursusel puudus juhend, millal agenti lisada.** Uus lehel `reference/agentide-komplektid.html`: põhireegel (kolm küsimust), 9 rolli ja millal neid lisada või mitte, kiired vastused küsimustele (implementer, tester, security, architect, analyst, optimizer, SQL, backend/frontend, lead), kolm komplekti (A minimaalne, B väike, C täielik), kolm näidet ja kokkupanemise reeglid.

## Files Changed

- `reference/agentide-komplektid.html` (uus).
- `reference/agent-roles.html`: link komplektide lehele.
- `lessons/0006-rollid-ja-load.html`: viide komplektide lehele.
- `index.html`: jaotis 4 lisatud link.

## Result

- `tools/check_course.py`: PROBLEMS: 0. Kõik lingid lahenevad, pikki kriipse ei ole.
- Headless Chromium: indeksist avaneb komplektide leht, 3 tabelit, konsooli vigu ei ole.
- Staatus: komplekti C rollidele (analyst, architect, backend, frontend, sql, tester, security, optimizer) agendifaile veel ei ole. Need tuleb luua enne kasutamist.

---

# 2026-12-24 - Töö piir mallides

**Kuupäev:** 2026-12-24

## Issues Fixed

1. **Mallidel puudus reegel töö piiri ja testide mahu kohta.** Lisatud jaotis "Töö piir" nii koduprojekti `CLAUDE.md` kui tööprojekti `AGENTS.md` malli. Asendab rea "Iga muudatuse lõpus käivita vähemalt testid".

## Files Changed

- `templates/CLAUDE.md`: jaotis "Töö piir" (4 reeglit).
- `templates/AGENTS.md`: sama jaotis.

## Result

- Reegel "Opus 5.6 ja teiste agentide vastuväited" (mitme-agendi rida) jäi lisamata. Lisan lead-agendi malli pärast katset.
- Allikas on teisene blogipostitus. Arvu "61 435 küsimust päevas" ja mudeli käitumist ei ole kontrollitud.

---

# 2026-12-23 - Riba tihendus ja edenemine ribal

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Riba ülaosas oli tühi ruum.** Riba jäi `body` ülemise padding'u (3 rem) alla ja sellele lisandus ala-margin. Nüüd riba algab lehe ülaservast, ala-margin on 1 rem.
2. **Edenemine oli ainult indeksis.** Riba näitab nüüd "Kviisid X / 3, õigesti Y" ja väikest riba. Uueneb kohe kviisi vastusega ja püsib reloadil.

## Files Changed

- `assets/style.css`: `.ribanav` margin `-3rem -1.5rem 1rem`, padding `0.6rem 1.5rem`. Lisatud `.ribanav-edenemine`, `.ribanav-edenemine-riba`.
- `assets/nav.js`: edenemise tekst ja riba.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium: riba top 0, pealkiri 68 px. Edenemine 0 → 2 / 3 → reloadil säilib. Konsooli vigu ei ole.

---

# 2026-12-23 - Sticky õppetunni riba kõigil õppetundidel

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Navigatsioon oli ainult lehe lõpus.** Riba on nüüd kõigil 27 õppetunnil. Viidete menüü sulgub, kui vajutad mujale või Escape'i.

## Files Changed

- `assets/nav.js`: viidete menüü sulgub klõpsuga mujale ja Escape'iga.
- `lessons/*.html`: lisatud `nav.js` (26 õppetundi, 0015 oli juba).

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium: riba ja 27 valikut igal testitud õppetunnil (0001, 0015, 0022, 0027), menüü sulgub klõpsuga mujale ja Escape'iga. Konsooli vigu ei ole.

---

# 2026-12-23 - Sticky õppetunni riba (prototüüp 0015)

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Õppetunni navigeerimine oli ainult lehe lõpus.** Prototüüp: ülal kinnituv riba õppetunni valikuga, eelmise ja järgmise lingiga ning viidete menüüga. Tehtud ainult õppetunnile 0015, et proovida.

## Files Changed

- `assets/nav.js` (uus): riba ehitus, õppetundide loend (27), viidete menüü (õppetunni "Viited" ja 7 põhilist referentsi).
- `assets/style.css`: riba stiilid, `h2 { scroll-margin-top }`, prindireegel peidab riba.
- `lessons/0015-arendusvoog-ja-sisseviimine.html`: lisatud `nav.js`.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium 1440 px: riba ja 27 valikut on olemas, menüü avaneb, riba jääb kerides ülesse, valik viib õppetundi 0014. Konsooli vigu ei ole.
- Õppetund 0016 riba ei näita, sest sinna ei ole `nav.js`-i lisatud.

---

# 2026-12-23 - Indeksi viited õppetundides

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Indeksi viited ei olnud kõigis vastavates õppetundides.** Indeksi 22 referentsi on nüüd kõik lingitud vähemalt ühest õppetunnist. Puudu olid 0006 (load ja agendid), 0010 (tööriistade kaart), 0022 (spec-driven juhend), 0025 ja 0027 (katsete register).
2. **Indeksi jaotis 1 "Kasutusele" viitas `templates/README.md`-le ainult koodina.** Nüüd on link vaatele.

## Files Changed

- `lessons/0006-rollid-ja-load.html`: lisatud "Load ja permissions", "Agendid ja skillid: formaadid".
- `lessons/0011-uhtlus-projektides.html`: lisatud "Tööriistade seadistuste kaart".
- `lessons/0022-tuhi-projekt-stack-ja-alus.html`: lisatud "Spec-driven arendus: juhend".
- `lessons/0025-spec-kit-workflow.html` ja `0027-voordlus-ja-otsus.html`: lisatud "Katsete register".
- `index.html`: jaotise 1 link `templates/README.md`-le.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium: indeksi mallide link ja 0022 spec-driven link avanevad, konsooli vigu ei ole.

---

# 2026-12-23 - Paigutuse valik ja edenemise sildid

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Paigutust ei saanud vahetada.** Nüüd on nupp indeksis: lai (1200 px, 4 kaarti reas) või kitsas (960 px, 3 kaarti reas). Valik jääb brauserisse ja kehtib kõigil lehtedel.
2. **Edenemise sildid erinesid teise projekti omadest.** Kaardil on nüüd "Pole alustatud", "Alustatud: X / 3 kviisi" või "Kviisid tehtud: X / 3 õigesti" (sama tekst mis teises projektis).
3. **Indeks oli 3 plokki.** Nüüd on 4: Juhendid, plaan ja rollid 0001 kuni 0007; Sessioonid, load ja mõõtmine 0008 kuni 0014; Arendusvoog ja juhtimine 0015 kuni 0018; Spec-driven arendus 0019 kuni 0027.

## Files Changed

- `assets/kujundus.js` (uus): paigutuse valik, võti `ai-kontekst:kujundus:v1`. Lisatud kõigi HTML-lehtede head-i (50 lehte).
- `assets/style.css`: `--kaart-veerud`, `html[data-kujundus="kitsas"]` (960 px, 3 veergu), kaardiruudustiku mobiilireeglid, nupu stiil.
- `assets/quiz.js`: salvestab vastuse koos `ok` väärtusega (õige/vale), et indeks saaks õigete arvu.
- `index.html`: paigutuse nupp, progressi sildid, 4 plokki.
- `tools/md_vaade.py`: vaate lehele lisatud `kujundus.js`. `vaade/` genereeritud uuesti.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium 1440 px: lai 1200 px ja 4 veergu, kitsas 960 px ja 3 veergu, valik püsib lehelt lehele ja reloadil. Edenemise sildid ja lähtestus töötavad. Konsooli vigu ei ole.

---

# 2026-12-23 - Laiem layout ja grupeeritud indeks

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Lehed olid liiga kitsad.** Kõigi lehtede laius oli 643 px (`--measure: 68ch`). Nüüd on 1200 px, sama mis indeksil ja md-vaatel.
2. **Indeks oli 27 rea pikkune loend.** Nüüd on neli plokki kaartidena (sama muster mis teises projektis): Juhendid, plaan ja rollid 0001 kuni 0007, Sessioonid, load ja mõõtmine 0008 kuni 0014, Arendusvoog ja juhtimine 0015 kuni 0018, Spec-driven arendus 0019 kuni 0027. Iga kaart näitab numbrit, pealkirja ja edenemise märki.

## Files Changed

- `assets/style.css`: `--measure` 1200 px; stiilid `.grupp`, `.kaart-grid`, `.kaart-kaart`, `.staatus` (asendas `.edenemine`).
- `index.html`: jaotis 2 grupeeritud kaartideks; progressi skript loeb kaarte.
- `tools/md_vaade.py`: eemaldatud `leht-lai` klass (laius tuleb nüüd CSS-ist). `vaade/` genereeritud uuesti.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium 1440 px laiuses ekraanil: indeks ja õppetund 1200 px, indeksil 27 kaarti, 4 veergu. Edenemise test (vastus, reload, märgid, lähtestus) läbib, konsooli vigu ei ole.

---

# 2026-12-23 - Markdown-vaade templates/ kaustale

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **md-failid avanesid brauseris toortekstina.** `templates/README.md` ja teised mallid olid ilma kujunduseta. Nüüd genereerib skript igast md-failist HTML-lehe kujundatud vaate ja tabiga "Toorsisu".

## Files Changed

- `tools/md_vaade.py` (uus): genereerib `vaade/` kausta templates/ md-failidest. Vajab paketti `markdown`.
- `tools/requirements.txt` (uus): `markdown>=3.5`.
- `vaade/` (uus, genereeritud): 20 HTML-lehte, sama struktuur mis `templates/`.
- `.gitignore` (uus): `.venv/`. Kursusel on oma `.venv` (`python3 -m venv .venv`).
- `index.html`: jaotise "5. Mallid" ja jaotise "1." link suunab `vaade/templates/README.html`-le.
- `assets/style.css`: stiilid `.allikas`, `.tabs`, `#toor`.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium `file://` kaudu: vaade avaneb, h1 ja tabel renderdatud, tab "Toorsisu" näitab toorteksti, avaleht töötab. Konsooli vigu ei ole.
- Kõik lingid vaate HTML-ides lahenevad.

## Technical Details

- Genereerimine: `.venv/bin/python tools/md_vaade.py`. Pärast md-muudatust tuleb skript uuesti käivitada. `vaade/` kustutatakse ja luuakse iga kord uuesti.
- Lingid md-failides suunatakse vaate HTML-ile, muud suhtelised lingid kohandatakse vaate asukoha järgi.
- Vaate laius: `body.leht-lai` 980 px (õppetunnid ja referentsid jäävad 643 px).

---

# 2026-12-23 - Edenemise salvestus ja lähtestamine

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Edenemist ei jälgitud.** Kviisi vastus kadus reloadiga ja indeksis ei näinud, mis on tehtud. Nüüd salvestatakse brauseri localStorage'isse võtmega `ai-kontekst:edenemine:v1`.

## Files Changed

- `assets/quiz.js`: salvestab külastuse ja kviisi vastused, taastab vastatud kviisid reloadil, eksponeerib `window.Edenemine` (load, reset).
- `index.html`: teekonna loendile märgid (avatud, pooleli, lõpetatud), kokkuvõte "Lõpetatud X / 27", nupp "Lähtesta edenemine" koos kinnitusega.
- `assets/style.css`: stiilid `.edenemine` ja `.edenemine-kokkuvote`.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium `file://` kaudu: vastus püsib reloadil, indeksis on märgid, lähtestus tühjendab salvestuse. Konsooli vigu ei ole.

## Technical Details

- Õppetükk on lõpetatud, kui kõik tema kviisid on vastatud.
- Edenemine on ainult selles brauseris ja profiilis. Teise projekti võtit ega skripti ei kasutata.

---

# 2026-12-23 - Mallide link ja viited õppetundides 0017, 0018, 0026

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Mallide jaotis ei viidanud failile.** `templates/README.md` oli kirjutatud koodina, mitte lingina. Nüüd on link ja jaotis nimetab kaks varianti (tööprojekt, koduprojekt).
2. **Kolm õppetundi ilma referentsilinkideta.** 0017, 0018 ja 0026 viitasid ainult õppetundidele. Nüüd on igas vähemalt üks link `reference/` lehele.

## Files Changed

- `index.html`: jaotis "5. Mallid" linkib `templates/README.md`-le.
- `lessons/0017-kontekst-tuhi-projekt.html`: viited `instruction-layers` ja `projekti-struktuur`.
- `lessons/0018-kontekst-suur-migratsioon.html`: viide `long-task-harness`.
- `lessons/0026-suur-migratsioon.html`: viited `spec-driven` ja `katsetused`.

## Result

- `tools/check_course.py`: PROBLEMS: 0. Kõik kohalikud lingid lahenevad. Pikki kriipse ei ole.
- `templates/README.md` avaneb brauseris tekstina (Markdown ei renderdu).

---

# 2026-12-23 - Kuidas kasutada plokk indeksis

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Kursuse alustamine oli kirjeldamata.** Indeksis ei öeldud, et kursus avaneb brauseris ilma serveri ja localhost-pordita, ega seda, kuidas harjutused ja agendid käivad.

## Files Changed

- `index.html`: lisatud callout "Kuidas kasutada" enne jaotist "1. Kuidas võtta kasutusele". Neli sammu: ava `index.html` file-süsteemist, loe 0001 kuni 0027, harjutused oma projektis, agendid projekti kaustast.

## Result

- `tools/check_course.py`: PROBLEMS: 0.
- Headless Chromium `file://` kaudu: indeks avaneb, plokk on nähtav, konsooli vigu ei ole.

---

# 2026-12-23 - Õppetükkide järjekorra ja linkide audit

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Valed viited õppetükkide vahel.** 0017 viitas workflow katsele valesti 0022-le (õige: 0025, jaotis 10). 0018 ja 0026 viitasid valmisdefinitsioonile valesti 0022 ja 0024-le (õige: 0025, jaotis 11).
2. **Vananenud kontekstipõhine vahemik.** 0027 võrdluse tabeli päis ja reference/spec-driven ütlesid "0001-0016". Õige on "0001-0018".
3. **Viited spec-driven lehel.** Pealkirjad ei vastanud õppetükkide uutele pealkirjadele, kontekstipõhised 0017 ja 0018 puudusid loendist.

## Result

- Kontrollitud: 27 õppetükki, järjestus 0001 kuni 0027, iga õppetund viitab järgmisele. Pealkirja number vastab failinimele. Kõik 3 kviisi igal õppetunnil.
- Kõik lingid ja ankrud (lessons, reference, index) on olemas. Indeksi teekond on sorditud.
- Pikki kriipse ei ole. `python3 tools/check_course.py`: PROBLEMS: 0.

## Technical Details

- Ümbernumbrimisel tekkinud juhud, mis tekstis jäid valedeks, leiti ridade kaupa läbi vaadates. Statistika `p = 0,0017` parandati enne (eelmine HISTORY kirje).
- Commit'i ei tehtud.

# 2026-12-23 - Kontekstipõhised tühi projekt ja suur migratsioon eraldi õppetundidena

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Kontekstipõhises voos puudusid tühja projekti ja suure migratsiooni õppetükid.** Lisatud 0017 "Tühi projekt kontekstipõhiselt" ja 0018 "Suur migratsioon kontekstipõhiselt". Mõlemad kasutavad malle ja tööriistu, mida kursus juba sisaldab (CLAUDE.md, AGENTS.md, docs/plans, LEAD.md, implementer, reviewer, check-owners.sh).
2. **Spec-kit'i variandid kattusid kontekstipõhiste jaotistega.** 0022 ja 0026 kontekstipõhised jaotised asendati viidetega uutele õppetükkidele. Pealkirjad täpsustatud "spec-kit'iga".
3. **Ümbernumbrimine.** Spec-moodul 0017-0025 -> 0019-0027 (+2). Kõik viited, indeks, spec-driven, katsete register, NOTES ja RESOURCES uuendatud.

## Files Changed

- `lessons/0017-kontekst-tuhi-projekt.html` (uus): stack enne agenti, juhend (CLAUDE.md/AGENTS.md), ADR, verify, esimene plaan, agendid, 3 kviisi.
- `lessons/0018-kontekst-suur-migratsioon.html` (uus): otsustusreegel, faasid, passes, characterization testid, omanikud, agendid, valmisdefinitsioon, piirid, 3 kviisi.
- `lessons/0016`: järgmine link 0017.
- `lessons/0022`, `0026`: kontekstipõhine jaotis asendatud viitega, pealkiri spec-kit'iga.
- Ümber nummerdatud: 0019 ... 0027 (failid ja viited).
- `index.html`: samm 3 ja 4 ning teekond.

## Result

- `python3 tools/check_course.py`: 27 õppetundi, PROBLEMS: 0.
- Ahel 0001 kuni 0027 järjestikune. Igal õppetunnil kolm kviisi. Indeksi lingid kontrollitud.
- Dashe ei ole.

## Technical Details

- Ümbernumbrimisel tekkis viga: regex muutis statistilise väärtuse `p = 0,0017` väärtuseks `0,0019` (lesson 0011 ja reference/metrics). Parandatud tagasi `0,0017`-ks. Kontroll: decimal-konteksti otsing ei leidnud teisi juhte.
- HISTORY vanad kirjed jäid vanade numbritega (log).
- Commit'i ei tehtud.

# 2026-12-23 - Tühi projekt ja suur migratsioon eraldi õppetundidena

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Tühja projekti stack ja suur migratsioon olid kokku segatud või puudusid.** Lisatud kaks õppetükki: 0020 "Tühi projekt: stack ja alus" ja 0024 "Suur migratsioon: faasid, characterization testid, moodulid". Mõlemas on spec-kit'i variant ja kontekstipõhine variant.
2. **Õppetükkide järjekord.** Uus järjekord: 0019 lab, 0020 tühi projekt, 0021 olemasolev kood, 0022 versioonid, 0023 workflow, 0024 suur migratsioon, 0025 võrdlus ja otsus.

## Files Changed

- Ümbernumbrimine: 0020->0021, 0021->0022, 0022->0023, 0023->0025. Failid, pealkirjad, viited, index, spec-driven, katsete register ja NOTES on uuendatud. HISTORY vanad kirjed jäid vanade numbritega.
- `lessons/0020-tuhi-projekt-stack-ja-alus.html` (uus): stack enne agenti, verify enne esimest funktsiooni, constitution ja ADR, kontekstipõhine variant, 3 kviisi.
- `lessons/0024-suur-migratsioon.html` (uus): otsustusreegel, faasid, characterization testid, AC näide, agendid, piirid, kontekstipõhine variant, 3 kviisi.
- `templates/docs/stack/_template.md` (uus): tehnoloogiapinna mall.
- `templates/docs/specs/migratsioon-template.md` (uus): suure migratsiooni spec-mall faasidega.
- `templates/README.md`: kaks uut rida tabelis.
- `lessons/0019`, `0023`: "Järgmine" lingid uues järjekorras.

## Result

- `python3 tools/check_course.py`: 25 õppetundi, PROBLEMS: 0.
- Ahel 0001 kuni 0025 järjestikune, viimane (0025) ilma järgmiseta. Igal õppetunnil kolm kviisi. Dashe ei ole.

## Technical Details

- Versioonid (kontrollitud 2026-12-23): Spring Boot 4.1.3 nõuab Java 17+ ja on ühilduv kuni Java 27-ga; Spring Framework 7.0.11+. Spring Boot 4.2.0 välja antud 19.11.2026 (ametlik blogi); 4.2 nõuete lehte ei õnnestunud lugeda. JDK 25 GA 16.09.2025; Oracle toetus kuni 09.2028, hiljem kuni 09.2033.
- Kontekstipõhine variant põhineb olemasolevatel mallidel ja õppetükkidel: docs/plans, LEAD.md, passes (0014), lead (0016).
- Commit'i ei tehtud.

# 2026-12-23 - Verify-värava vaikeväärtus templates/ kausta

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Testitud verify-värav oli ainult lessonis ja scratch-kaustas.** Lisatud kopeeritav mall `templates/workflows/verify-gate.yml`. Fail on identne katses kasutatuga (diff kontrollitud).

## Files Changed

- `templates/workflows/verify-gate.yml` (uus): shell-sammud `npx tsc --noEmit` ja `npx vitest run`, ilma agendi sammudeta.
- `templates/README.md`: uus jaotis "Spec-kit projekt (valikuline)" ja failitabeli rida.
- `lessons/0022-spec-kit-workflow.html`: viide mallile ja suhtelise tee käivitus.
- `reference/katsetused.html`: rida 25 (suhteline tee, run `fa2fcd26`, completed, 0 kr).

## Result

- Suhteline tee `workflows/verify-gate.yml` töötab projekti koopias: `completed`, run `fa2fcd26`.
- `python3 tools/check_course.py`: PROBLEMS: 0. Dashe ei ole.

## Technical Details

- Mall sisaldab Node/TypeScript käske. README ütleb, et need tuleb asendada projekti verify-käskudega.
- Käivitus ei kasuta agenti ega krediite.
- Commit'i ei tehtud.

# 2026-12-23 - Verify-värav workflow'sse ja valmisdefinitsioon

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Workflow'st puudus testi-värav.** `completed` ei tähendanud, et testid läbivad. Lisatud 0022 jaotis 11: shell-põhine verify-värav koos YAML-iga, mis on testitud.
2. **Valmisdefinitsioon puudus lessonitest.** Arendus loetakse tehtuks, kui review on OK ja testid läbivad. Lisatud 0022 jaotisse 11 ja 0023 riskide loendisse.

## Files Changed

- `lessons/0022-spec-kit-workflow.html`: uus jaotis 11 "Verify-värav workflow'sse"; järgnevad jaotised nummerdati ümber (harjutus 12, kontroll 13, allikad 14, viited 15).
- `lessons/0023-voordlus-ja-otsus.html`: riskide loendis punkt "Completed ei tähenda valmis".
- `reference/katsetused.html`: read 23 (läbiv verify-gate, run `2fd7b42b`) ja 24 (punane test, run `fbc804e1`), 0 krediiti.

## Result

- Lessonis olev YAML on identne katses kasutatud failiga (kontrollitud diffiga).
- `python3 tools/check_course.py`: 23 õppetundi, PROBLEMS: 0. Dashe ei ole.
- Katsed: läbiv projekt `completed`; punane test `failed`, väljumiskood 1.

## Technical Details

- ShellStep: nullist erinev väljumiskood teeb sammu `failed`. Run lõpeb `failed`.
- Shell-käske ei sandboxita (koodi märkus ShellStep juures). Dokumenteeritud ohuna.
- Nõuanne: avatud ülesanne, mida testid ei kata (nt T022 jõudlus), tähendab, et asi ei ole valmis.
- Commit'i ei tehtud.

# 2026-12-23 - Harjutused õppetundides 0001-0014

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Alus-osas (0001-0014) puudus ühtlane harjutus.** Lisatud "Harjutus" jaotis üheksasse õppetundi, kus praktiline samm annab midagi juurde: 0001, 0002, 0005, 0006, 0007, 0008, 0009, 0013, 0014. Igal harjutusel on 4 sammu ja oodatud tulemus.
2. **Jäeti tahtlikult:** 0011 (õppetükis on juba mõõtmise kava), 0003, 0004 ja 0010 (on juba harjutus).
3. **0012.** Olemasolev "Katse oma repos" nimetati "Harjutus: katse oma repos" (see oli juba harjutus, nimi oli ebaselge).

## Files Changed

- `lessons/0001`, `0002`, `0005`, `0006`, `0007`, `0008`, `0009`, `0013`, `0014`: uus jaotis "Harjutus" enne kontrollküsimusi; järgnevad jaotised nummerdati ümber.
- `lessons/0012`: pealkiri "4. Harjutus: katse oma repos".
- `tasks/todo.md`: partii 4 plaan.

## Result

- `python3 tools/check_course.py`: 23 õppetundi, PROBLEMS: 0.
- Kõigil üheksal õppetunnil on endiselt 3 kviisi. Jaotiste numbrid on järjestikused. Ükski õppetund ei viita oma jaotise numbrile.
- Järjestus "Järgmine" ahelas ei muutunud. Dashe ei ole.

## Technical Details

- Harjutuste lisamist tegi skript, mis leiab kontrollküsimuste jaotise pealkirja teksti järgi (ID-d ei olnud ühtsed, 0014 kasutab `kontroll`). Skript nummerdab järgnevad jaotised +1 ja lisab harjutuse kontrolli ette.
- Harjutused kasutavad ainult õppetunni enda käske ja mõisteid (näiteks `/context all`, `copilot instruction list`, `Bash(git push *)`, Rule of Two, passes-väli). Uusi väiteid ei lisatud.
- Ohutus: deny-reegli kontrollis kasutatakse `git push --dry-run`, mis ei saada midagi välja, aga läheb samuti reegli alla.
- Commit'i ei tehtud.

# 2026-12-23 - Workflow katse, õppekava ümberjärjestus ja katsete register

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Workflow käivitamata.** Käivitatud scratch-koopias: spec, plan, tasks, implement ja reject-tee. Tulemused: `lessons/0022` jaotis 10, `0023` mõõtmised, `reference/katsetused.html`.
2. **Õppekava järjekord.** Võrdlus ja otsus (vana 0020) asus praktikast ette, kuigi see peab tulema katsete järel. Ümber nummerdatud: 0020 olemasolev kood, 0021 versioonid ja hooldus, 0022 workflow, 0023 võrdlus ja otsus.
3. **Õppetundide ahel katkes.** 0013 ütles "kursuse viimane õppetund" ja 0014, 0015, 0016 ei viidanud järgmisele. Lisatud. 0022 viitas vales järjekorras järgmisele. Parandatud. Kontrollitud: iga õppetund viitab järgmisele.
4. **0019 vananenud väide.** "Ei ole käivitatud" asendatud tulemusega (constitution, workflow).

## Files Changed

- `lessons/0020-spec-kit-olemasoleval-koodil.html` (vana 0021), `0021-spec-kit-versioonid-ja-hooldus.html` (vana 0022), `0022-spec-kit-workflow.html` (vana 0023), `0023-voordlus-ja-otsus.html` (vana 0020): nimed, pealkirjad, viited, "Järgmine" lingid.
- `lessons/0022-spec-kit-workflow.html`: jaotis 10 "Meie katse" (käivitused, gate, krediidid, spec väljavõte, tehnoloogiapinna eeldus, testid); gate ja run ID ajakohastatud; ohud täiendatud (`--yolo`, eeldused, converge); harjutuse peatükk nihkus 11.
- `lessons/0023-voordlus-ja-otsus.html`: alajaotis "Meie mõõtmised" (6 rida, ~117 krediiti).
- `lessons/0019-spec-kit-labor.html`: workflow lõik ja viited.
- `lessons/0013`, `0014`, `0015`, `0016`: "Järgmine" link.
- `reference/katsetused.html` (uus): 22 katset, staatus, mõõdik, õppetunni link, testimata loetelu.
- `reference/spec-driven.html`, `index.html`: uued nimed ja register.
- `NOTES.md`: ümbernumbrimine, workflow seis, lahtised punktid.

## Result

- `python3 tools/check_course.py`: 23 õppetundi, PROBLEMS: 0.
- Ahel: 0001 kuni 0023 järjestikune. Indeksi lingid ja registri lingid kontrollitud.
- Workflow: spec-gate approve ja reject töötavad. Run lõppes `completed` (kõik 6 sammu). Krediidid: 14,19 + 18,48 + 14,45 + 39,31 + 13,47 = 99,90 workflow'st, constitution 17,58, kokku 117,48.
- Sõltumatu kontroll: `npx tsc --noEmit` exit 0; `npx vitest run` 3 faili, 23 testi läbi.
- T022 (jõudlustest 5 000 kirjega) ei tehtud. Implement ütles seda ise.

## Technical Details

- Ümbernumbrimine: 0020→0023, 0021→0020, 0022→0021, 0023→0022. Vanad HISTORY kirjed jäid vanade numbritega, sest need on logi.
- Workflow run-id: `73cc8806` (approve, completed), `14323b31` (reject, aborted, exit 1, "Gate rejected by user at step 'review-spec'").
- Resume väljund trükib `copilot --resume=... --yolo`: agent töötab ilma kinnitusteta.
- Plan valis tehnoloogiapinna repos, kus koodi ei olnud. Meie kinnitasime plaani muutmata.
- Scratch-koopiad: `agent-workflow`, `agent-reject`, `agent-constitution`. Ajutised.
- Commit'i ei tehtud.

# 2026-12-23 - Constitution agendist ja workflow'i õppetund 0023

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Workflow'st puudus juhend ja õppetund.** Lisatud `lessons/0023-spec-kit-workflow.html`: sammud, gate'id, mida workflow ei tee, enne käivitamist vaatamine, käivitus, gate'i otsus, jälgimine, nimed, ohud, harjutus.
2. **0019 "Ei ole käivitatud" väide oli vananenud.** Constitution'i käivitus on nüüd dokumenteeritud.

## Files Changed

- `lessons/0023-spec-kit-workflow.html` (uus): 3 kviisi, harjutus.
- `lessons/0019-spec-kit-labor.html`: alajaotis "Constitution: käivitus agendist (2026-12-23)"; viide 0023-le.
- `index.html`: 0023 teekonnas ja sammus 4.
- `reference/spec-driven.html`: viide 0023-le.
- `RESOURCES.md`: kohalikud CLI-kontrollid; lahtiste punktide tekst.
- `NOTES.md`: 23 õppetundi; lahtised punktid.

## Result

- Constitution'i käsk `/speckit-constitution` (kolm põhimõtet) käivitati scratch-koopias. Exit 0, 42 sekundit, 17,58 krediiti.
- Muudeti ainult `.specify/memory/constitution.md` (kontroll `diff -rq`). Ajutist `.new` faili ei jäänud.
- Agent lisas kaks sektsiooni, mida ei küsitud (Additional Constraints, Development Workflow). Õppetunnis märgitud.
- `python3 tools/check_course.py`: 23 õppetundi, PROBLEMS: 0.

## Technical Details

- Käsk: `copilot -p "/speckit-constitution ..." --allow-all-tools --no-ask-user --max-ai-credits 30 --no-auto-update` scratch-koopia kaustas. `--max-ai-credits` alla 30 annab vea "Use at least 30 AI credits".
- Workflow: `specify workflow info`, `resolve`, `list` ja YAML parse. `specify workflow run` ei ole dry-run; run ei ole käivitatud.
- Gate'i otsuse mehhanism (verdict sisend pärast pausi) ja run ID kuju ei ole kontrollitud.
- Commit'i ei tehtud.


**Kuupäev:** 2026-12-23

## Issues Fixed

1. **0019 vale kaustatee.** Jaotis 6 ja harjutus näitasid `specs/<haru>/`. Test ja `create-new-feature.sh` näitavad `specs/NNN-nimi/`. Parandatud.
2. **0019 vale constitution'i tee harjutuses.** `memory/constitution.md` asendatud kujuga `.specify/memory/constitution.md`.
3. **0019 Fowleri haru väide.** Märgitud lahtiseks: meie test ei loonud harusid. Core-skript haru ei loo, harud tulevad git-laiendusest.
4. **Selgus puudus.** Lisatud, mis spec-kit on (CLI, skillid, agent, skriptid) ja mida see ei lisa (server, mudel).

## Files Changed

- `lessons/0019-spec-kit-labor.html`: "Mis see on, täpsemalt"; Fowleri lause; `specs/NNN-nimi/` tabel ja numeratsiooni selgitus; alajaotis workflow'st (ei ole proovitud); harjutus: õiged teed ja oodatud tulemus agendi sammudele.
- `lessons/0022-spec-kit-versioonid-ja-hooldus.html`: alajaotis "Uus feature samas projektis" (NNN, feature.json, git-laiend); alajaotis "Harness spec-kit'i vastu (meie tõlgendus)".

## Result

- `python3 tools/check_course.py`: 22 õppetundi, PROBLEMS: 0.
- Vanad valed teed otsitud: ei ole alles.

## Technical Details

- `create-new-feature.sh`: number `%03d`, vaikimisi järjestikune; `--timestamp` annab ajatempli. Kaust `specs/<NNN-nimi>/`, `spec.md` mallist, `.specify/feature.json` uuendatud. Haru loomise käsku skriptis ei ole.
- `.specify/workflows/speckit/workflow.yml`: specify, review-spec (approve/reject, on_reject abort), plan, review-plan, tasks, implement. Ei ole käivitatud.
- "harness" ei esine spec-kit'i genereeritud failides ega paketis (grep, 0 vastet). Vastendus lessonis on meie oma.
- Commit'i ei tehtud.

## Kontrollid (2026-12-23)

Käivitatud skriptid ja registrikäsud scratch-koopiatel. Agendit ei käivitatud, krediite ei kulunud.

- `create-new-feature.sh` ilma gitita: esimene feature loob `specs/001-paeviku-otsing/` koos `spec.md`-ga, teine `specs/002-csv-eksport/`. `.specify/feature.json` sisu: `{"feature_directory":"specs/001-paeviku-otsing"}`.
- Git-repo: haru ei tekkinud, ainult `main`. Core-skript haru ei loo.
- `--timestamp`: kaust `specs/20261223-165957-paeviku-otsing/`.
- `spec.md` algab mallina, kus on kohad `[FEATURE NAME]` ja `[###-feature-name]`.
- Init ei lisa mudeli ega MCP seadistust (otsing: ainult sõna "Data Model" malli sees). `specify mcp` on eraldi katseline käsk.
- `specify workflow info speckit`: 6 sammu, 2 gate'i (approve/reject). YAML parse OK.
- `specify workflow run` ei tohi dry-run lippu, seega käivitust ei tehtud.
- Workflow ja registri nimi on `speckit.specify` (punktiga), skilli kaust on `speckit-specify`. Kuidas käivitusel seostuvad, pole kontrollitud.
- Parandused: 0019 (MCP märkus, workflow käsk ja nimede erinevus), 0022 (feature.json sisu, spec.md kohad).

# 2026-12-23 - Spec-kit praktikas, olemasolev kood ja versioonimine

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Kursusel puudusid juhendid olemasoleva koodi, versioonimise ja uue projekti algusele.**
   - Probleem: 0019 kirjeldas ainult uut Taskify projekti. Uuendamise rida oli vale ("Skills already on disk are not rewritten automatically.").
   - Põhjus: spec-kit'i lehed installation, cli, upgrade, existing-projects, customization, evolving-specs, cheat-sheet ja CHANGELOG olid lugemata.
   - Lahendus: lehed loetud. Lisatud 0021 (olemasolev kood) ja 0022 (versioonid, muutmine, hooldus). 0019 parandatud.

2. **0019 vale failitee.** `memory/constitution.md` asendatud kujuga `.specify/memory/constitution.md` (proovitud).

3. **0019 Copilot käsu kuju.** Skills-režiimis on `/speckit-specify` (integrations/cli.html). Punktiga kuju on dokumentatsiooni viidetes.

## Files Changed

- `lessons/0019-spec-kit-labor.html`: uvx-märkus, käsu kuju, failitee, praktiline proov, uue projekti alguskontroll, uuendamine, lugemata lõik asendatud loetud allikatega, viited.
- `lessons/0021-spec-kit-olemasoleval-koodil.html` (uus): init mõju tabel, baseline, constitution allikatest, piiritletud esimene funktsioon, piirid spec-is, plaani kontroll, riskid, harjutus, 3 kviisi.
- `lessons/0022-spec-kit-versioonid-ja-hooldus.html` (uus): kolm kihti (CLI, projektifailid, spec), proovi tulemused, kohandused, spec muutmise järjekord, versioonimine Gitis (meie soovitus), CLI versiooni valik, hooldusreeglid, harjutus, 3 kviisi.
- `index.html`: 0021 ja 0022 teekonnas; samm 4 vahemik 0017 kuni 0022.
- `reference/spec-driven.html`: lingid 0021 ja 0022 (tööriistast sõltumatu voog, hooldus, brownfield, viited).
- `RESOURCES.md`: spec-kit lehed, CHANGELOG, presets/extensions, integrations; lahtised punktid uuendatud; uuendamise väide parandatud.
- `NOTES.md`: jätkupunktid (22 õppetundi, lahtised punktid).
- `tasks/todo.md`: partii 2 plaan ja staatus.

## Result

- `python3 tools/check_course.py`: 22 õppetundi, PROBLEMS: 0.
- Proov (CLI 1.5.1, uvx, scratchpad): uus projekt, olemasolev repo `--here --force`, uuendus ilma `--force`-ita (peatub), puhas uuendus, `--force`. Tulemused lessonites 0019, 0021 ja 0022.
- Commit'i ei tehtud.

## Technical Details

- Proov käis `uvx --from specify-cli specify` kaudu, globaalset paigaldust ei tehtud.
- Brownfield init lisas ainult `.specify/` ja `.github/skills/`. Jälgitud failid (README, src, docs, copilot-instructions) ei muutunud.
- Uuendus ilma `--force`-ita: exit 1 muudetud skilli korral, muudatus jäi alles. Puhas uuendus säilitas konstitutsiooni muudatuse. Teade: 13 jagatud teed ei uuendatud (vajab `--force`).
- Ei testitud: `specify self upgrade`, konfliktiga init, agendi slash-käsud, versioonide vahelist uuendust (proovitud ainult 1.5.1).
- `.specify/init-options.json`: `"feature_numbering": "sequential"`. Dokumentatsioonis numeratsiooni reeglit ei leitud.

# 2026-12-23 - NOTES jätkupunktid 3 ja 4 (Copilot context ja failipääs)

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Copilot context management leht andis 404.**
   - Probleem: lesson 0008, `session-hygiene.html` ja `RESOURCES.md` viitasid vanale aadressile `how-tos/copilot-cli/context-management`.
   - Põhjus: aadress on ümber tõstetud (praegu `concepts/agents/copilot-cli/context-management`).
   - Lahendus: uus aadress loetud, HTTP 200. Lehel on 80% taustakokkuvõte ja 95% ootamine. Lehe järgi lävi sõltub kliendist ja seadistusest.

2. **Copilot CLI failipääs oli kinnitatud ainult ühe lehega.**
   - Probleem: responsible-use leht oli ainus allikas kataloogi piirangu kohta.
   - Lahendus: lisatud configure-copilot-cli leht (HTTP 200). Vaikimisi: praegune kataloog, alamkataloogid ja süsteemi temp-kataloog. Lisatud ka `--allow-all-paths` ja shell-teede heuristika.
   - Lahknevus: responsible-use mainib ainult käivituskataloogi. Märgitud lesson 0009 ja `permissions.html`-is.

3. **Lesson 0010 ei sisaldanud tööprojektide versioonierinevust.**
   - Lisatud kohalik märge: projekt A (Java 17 ehitusfailis, 21 `CLAUDE.md`-s) ja projekt B (`sourceCompatibility` 21, db-moodul 17). Märgitud kinnitamata.

## Files Changed

- `lessons/0008-sessiooni-hugieen.html`: sektsioon 5 uuendatud uue allikaga; allikate loend.
- `lessons/0009-load-ja-saladused.html`: failipääsu lõik ja configure-allikas.
- `lessons/0011-uhtlus-projektides.html`: tööprojektide versioonierinevuse märge (kinnitamata).
- `reference/session-hygiene.html`: lede ja automaatse kompaktsiooni lõik.
- `reference/glossary.html`: compaction rida.
- `reference/permissions.html`: lede, rida "Lähtekataloog", uus rida "Teede kontroll".
- `RESOURCES.md`: kaks uut ametlikku allikat; Gaps-punkt "context management" lahendatud.
- `NOTES.md`: jätkupunktid 3, 4 ja 6 uuendatud; vana staatus märgitud lahendatuks.
- `tasks/todo.md` (uus): töö plaan ja seis.
- `HISTORY.md` (uus): see kirje.

## Result

- `python3 tools/check_course.py`: 0 probleemi, 14 lessonit, 42 kviisi.
- Pikki kriipse muudetud failides ei ole.
- Avatud jääb: punkt 5 (live-kontroll Copilot agendiga, kasutaja otsus) ja punkt 6 (omanike kinnitus versioonierinevustele).

## Technical Details

- Lehed loeti web-fetch agendiga täies ulatuses, kuupäeva lehel ei ole. Kontrollitud 2026-12-23.
- Lehel on 80% ja 95% läved ainult Copilot CLI kohta. Claude Code lävi on eraldi.
- `--add-dir` ja `/cwd` ei ole configure-copilot-cli lehel. Need tuleb kontrollida command reference lehelt, kui vajad.
- Oma repo failid ei muutunud.

# 2026-12-23 - Arendusvoo juhendid, sisseviimine ja mallid

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Puudus terviklik arendusvoog ja sisseviimise juhend.**
   - Põhjus: õppetunnid käsitlevad teemasid eraldi (0001 kuni 0014), tervikut ei olnud.
   - Lahendus: kolm referentsi (`arendusvoog`, `sisseviimine`, `projekti-struktuur`) ja kopeeritavad mallid `templates/`.

2. **Juhendite faililaadimise väited olid vanad või puudulikud.**
   - Lahendus: Claude best practices, Claude memory (osaliselt), Copilot custom instructions support ja concepts loetud uuesti 2026-12-23.

3. **Alamagendi sügavus: projekti reegel vs dokumentatsioon.**
   - Lahendus: vastuolu kirjas NOTES-is ja RESOURCES-is. Ei muudetud projekti reeglit.

## Files Changed

- `reference/arendusvoog.html`, `reference/sisseviimine.html`, `reference/projekti-struktuur.html`: uued.
- `templates/`: AGENTS.md, CLAUDE.md, tasks/todo.md, HISTORY.md, docs/handover.md, docs/plans/_template.md. Uued.
- `RESOURCES.md`: Claude best practices, memory, sub-agents, agent teams; Gaps.
- `NOTES.md`: uus seis ja järgmised sammud.
- `tasks/todo.md`: plaan ja seis.

## Result

- Lehed on kirjutatud. Allikad: kõik loetud 2026-12-23. Lahtised: õppetund 0015 otsus, lead-reegli vastuolu, oma repo mudel.

## Technical Details

- Allikad loeti web-fetch agendiga. Sub-agents ja memory osaliselt (verbatim piir ~40 000 tähemärki). Copilot /fleet lühike.
- Alamagendi sügavuse väide kokkuvõttest (kolm kihti, env-muutuja) on märgitud kontrollimata; juhendid kasutavad seda ainult ettevaatlikult.
- Mallides on `[TÄIDA]` kohatäited, et ükski väärtus ei jääks kogemata sisse.

# 2026-12-23 - Juhendite parandus, Copilot ja Claude eraldamine, lessoni 0015 lisamine

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Tööprojektis ei tohi Claude-i kasutada, aga juhend soovitas ühte jagatud faili.**
   - Lahendus: Copilot failid `.github/` all, Claude failid `.claude/` all. AGENTS.md ja CLAUDE.md ei pea olema sama. Templates eraldatud.

2. **Lead soovitati opus mudelina ja alati.**
   - Lahendus: lead ainult siis, kui tööriistal pole sisseehitatud juhtimist. Odav mudel vaikimisi, kallim ainult vajadusel.

3. **Teams ja /fleet kirjeldused olid ebatäpsed või lühikesed.**
   - Lahendus: teammate'id ei kirjuta teineteist üle, suhtlus on valikuline. /fleet blogi (redirect 301) ja sub-agents täistekst loetud.

4. **Sub-agents ja memory olid osaliselt loetud.**
   - Lahendus: memory loetud täies ulatuses kahes osas; sub-agents kolmes osas. Efort ja foreground jäid kokkuvõttena, märgitud.

## Files Changed

- `reference/arendusvoog.html`, `reference/projekti-struktuur.html`, `reference/sisseviimine.html`: ümber kirjutatud.
- `lessons/0015-arendusvoog-ja-sisseviimine.html`: uus (lab, 3 kviisi, allikad).
- `lessons/0002`, `0004`, `0005`, `0006`, `0014`: viide uutele lehtedele.
- `templates/AGENTS.md` (Copilot), `templates/CLAUDE.md` (Claude, ilma @-impordita), `templates/claude/agents/reviewer.md`, `templates/github/agents/reviewer.agent.md`.
- `RESOURCES.md`, `NOTES.md`, `tasks/todo.md`.

## Result

- `python3 tools/check_course.py`: 0 probleemi, 15 lessonit, 33 faili, pikki kriipse ei ole.
- Lahtised: lead.md vastuolu (sub-agents nested lubatud), oma repo mudel (opus vs haiku), Copilot `.agent.md` laiend ja skillide formaat.

## Technical Details

- Sub-agents: vaikimisi kuni kolm kihti; `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`; mudeli järjekord kutse > fail > `CLAUDE_CODE_SUBAGENT_MODEL` > peasessioon.
- /fleet blogi: failid jagatud, lukustust ei ole; sõltuvused promptis; mudel custom agendi failis.

# 2026-12-23 - Lead, failikonfliktid, Copilot ja Claude formaadid, õppetund 0016

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Lead oli liiga lühike, versioonimata ja ilma konfliktikaitseta.**
   - Lahendus: `docs/lead/LEAD.md` (versioon 1.0.0), jaotis 0 ("kas tööriist suudab juhtida"), omanikud, worktree, `check-owners.sh`, merge ja üle kirjutamise reegel.

2. **Agendite ja skillide näited puudusid mõlemale tööriistale.**
   - Lahendus: `templates/claude/` ja `templates/github/` (lead, implementer, reviewer, verify skill). Copilot formaadid kontrollitud (custom agents, create agents CLI, create skills CLI).

3. **Vana väide: alamagent ei saa alamagenti.**
   - Lahendus: dokumentatsioon ütleb, et saab (vaikimisi kuni kolm kihti). Muudetud kursusel ja oma repo `docs/agent-team.md`-s. Oma repo `lead.md` jäi lahtiseks.

4. **Audit: 26 vastuolu või ebaselget lauset.**
   - Lahendus: parandatud (sandbox ja permissions.deny, AGENTS.md @-import, /reset kinnitamata, mudeli reegel, eesti keel).

## Files Changed

- `reference/`: `lead-ja-juhtimine.html` (uus), `agendi-ja-skilli-formaat.html` (uus), `arendusvoog.html`, `projekti-struktuur.html`, `sisseviimine.html` (ümber kirjutatud), `glossary`, `instruction-layers`, `instructions-checklist`, `cross-tool-config-map`, `session-hygiene`, `sync-checklist` (parandused).
- `lessons/`: `0016-lead-ja-failid.html` (uus); `0001`-`0004`, `0008`-`0012`, `0014`, `0015` (parandused).
- `index.html` (uus, alguspunkt).
- `templates/`: README.md, `claude/agents/` (lead, implementer, reviewer), `claude/skills/verify/`, `github/agents/` (lead, implementer, reviewer), `github/skills/verify/`, `docs/lead/LEAD.md`, `tools/check-owners.sh`, `docs/plans/_template.md`.
- `RESOURCES.md`, `NOTES.md`, `tasks/todo.md`.
- Oma repo: `docs/agent-team.md` (lead haiku; alamagentide lause). Ei commit'itud.

## Result

- `python3 tools/check_course.py`: PROBLEMS 0, 16 lessonit, 36 faili.
- `check-owners.sh` testitud: lubamatu fail tuvastatakse, kõik lubatud annab OK, vale kasutus annab koodi 2, mitte-git kaust annab koodi 2.
- Lahtised: oma repo `lead.md` step 5, Copilot mudeli väärtuste nimekiri, Claude efort ja foreground kokkuvõttena.

## Technical Details

- Allikad loeti web-fetch agendiga (haiku), täies ulatuses: custom agents configuration, create custom agents CLI, create skills CLI, Claude skills, Claude memory ja sub-agents.
- Copilot skill: `.github/skills/<nimi>/SKILL.md`; CLI loeb ka `.claude/skills/` ja `.agents/skills/`.
- Copilot agent: `.github/agents/*.agent.md` või `.md`; `description` kohustuslik; `model` valikuline.

# 2026-12-23 - Spec-driven arendus, haiku lead, kasutuselevõtu teekond

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Oma repo lead.md väitis, et alamagendid ei saa alamagente käivitada.**
   - Lahendus: step 5 parandatud. Reviewerid ei saa Agent-tööriista, mis on disaini otsus.

2. **Lead mudel oli sonnet (mallid) vs haiku (oma repo).**
   - Lahendus: haiku nii mallis kui lead-ja-juhtimine lehel. Üle vaadata, kui ei toimi.

3. **Puudus spec-driven käsitlus.**
   - Lahendus: uus referents, õppetunnid 0017 ja 0018, spec mall ja avalehe kasutuselevõtu teekond. Lisatud kihina, mitte asendusena.

## Files Changed

- `reference/spec-driven.html` (uus), `lessons/0017-spec-enne-koodi.html` (uus), `lessons/0018-spec-kit-labor.html` (uus).
- `templates/docs/specs/_template.md` (uus), `templates/README.md` (spec-rida), `templates/claude/agents/lead.md` (haiku).
- `reference/lead-ja-juhtimine.html` (lead haiku), `index.html` (teekond, kasutuselevõtt).
- `RESOURCES.md`, `NOTES.md`, `tasks/todo.md`.
- Oma repo: `.claude/agents/lead.md` (step 5). Ei commit'itud.

## Result

- `python3 tools/check_course.py`: PROBLEMS 0, 18 õppetundi.
- Lingid kõigis HTML-failides: 0 katkist.

## Technical Details

- Allikad loeti web-fetch agendiga (haiku), täies ulatuses: arXiv 2602.00180, Osmani "good spec", spec-kit README, spec-driven.md, integrations, artifacts.
- Spec-driven ei ole tõestatult parem; kirjeldus kajastab seda.

# 2026-12-23 - Spec-driven moodul: juhend, neli õppetundi, võrdlused

**Kuupäev:** 2026-12-23

## Issues Fixed

1. **Spec-driven käsitlus oli liiga lühike võrreldes kontekstipõhise kursusega.**
   - Lahendus: `reference/spec-driven.html` (kolm lähenemist, tööriistade võrdlus, eelised ja puudused, tõendite tase, millal) ja neli õppetundi (0017 mõisted, 0018 spec kirjutamine, 0019 spec-kit, 0020 võrdlus ja otsus).

2. **Võrdlused ja väited ei olnud kaetud tõenditega.**
   - Lahendus: iga eelis ja puudus on märgitud allikaga (TW, AR, FW, KI, OS). Lisatud tõendite taseme tabel (0020).

3. **Õppetund 0018 oli spec-kit lab; spec kirjutamine puudus.**
   - Lahendus: 0018 on nüüd spec kirjutamine, spec-kit lab on 0019. Vana fail eemaldatud.

## Files Changed

- `reference/spec-driven.html`: ümber kirjutatud (juhend).
- `lessons/0017-spec-enne-koodi.html`: ümber kirjutatud.
- `lessons/0018-spec-kirjutamine.html`: uus.
- `lessons/0019-spec-kit-labor.html`: uus (Taskify näide, voog, lab).
- `lessons/0020-voordlus-ja-otsus.html`: uus (võrdlused, eelised, puudused, otsus).
- `lessons/0018-spec-kit-labor.html`: eemaldatud (asendatud 0019-ga).
- `templates/docs/specs/_template.md` (EARS), `_naide-paeviku-otsing.md` (uus illustratsioon).
- `index.html`, `RESOURCES.md`, `NOTES.md`, `tasks/todo.md`.

## Result

- `python3 tools/check_course.py`: PROBLEMS 0 (20 õppetundi).
- Pikki kriipse ei ole. Lingid: kontrollitakse pärast viimast muudatust.

## Technical Details

- Allikad loeti web-fetch agendiga (haiku), täies ulatuses: Fowler, Thoughtworks, spec-kit quickstart, Kiro dokumentatsioon, arXiv, Osmani.
- Spec-kit quickstart ei näita spec.md sisu. Näide on meie illustratsioon ja on märgitud sellisena.
- Tööriistade võrdlus põhineb dokumentatsioonil ja Fowleri 2025 katsetel, mitte meie mõõtmistel.
