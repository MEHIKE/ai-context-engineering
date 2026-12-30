# Notes

## Jätkupunktid (uuendatud 2026-12-29)

Alusta siit, kui avad selle kausta uue sessiooniga.

### Seis
- Kursus: 28 õppetundi (0001 kuni 0028), 26 referentsi, avaleht `index.html`, vaated `vaade/` (sh mallide koodifailid).
- Kontroll: `python3 tools/check_course.py` annab `PROBLEMS: 0`. Kontrollib linke, kviisid, sticky riba, versioonirida ja mallide vaate olemasolu.
- Versioonid: iga lesson ja referents kannab rida "Viimati uuendatud: DATE, versioon N". Iga muutmine tõstab versiooni (CLAUDE.md reegel). Versioon 1 on algseis enne partii 34, partii 34 ja 35 tõstsid muudetud lessonite versiooni.
- Kviisid: iga lessoni vastusenupp on ilma lingita (`check_course.py` nõuab). Link nupu sees salvestas vastuse, nii et klõps lingile loeti vastuseks.
- Keelekontroll (estnltk spell_check ja check_translationese): 27 õppetundi on läbi loetud. 0028 ei ole. Parandused on kirjas HISTORY.md-s.
- Õppekäik on kontrollitud (2026-12-24): 0001 kuni 0028 järjekord, 0001 ja 0013 jäävad nii.
- Plaanid (plans): kursuse plaan (course plan) ja muud plaanifailid (other plan files), 99% juhtudest genereeritud AI poolt, mitte käsitsi kirjutatud. Süvitsi ei uuritud (kasutaja märge, 2026-12-26).

### Avatud punktid
1. Inglise tsitaadid ilma eestikeelse selgituseta: tõlkida või jätta lähtekeelde? Tsitaate on enamikus lessonites (mitte ainult 0010, 0014, 0028). (otsus)
2. Copilot live-kontroll agendiga: kas lisada harjutus lessonisse 0006 või 0001? (otsus)
3. Keelekontroll (estnltk, täistekst) tehtud 2026-12-25 lessonitele 0027 ja 0028. Pärisvigu ei leitud. Kandidaadid: 0027 quizi valikutes koma enne "Sest" (madal prioriteet); 0028 "arXiv:2602.00180" on väärpositiiv; 0028 tabelite tihedus on struktuuri tõttu. Parandusi ei tehtud.
4. Verify-gate käsk: 0025 kasutab teed `workflows/verify-gate.yml`, katsete registris on mõlemad kujud. Katsete logid jäid muutmata. (otsus, kas ühtlustada logi)
5. Lead-agendil on Edit, Write, Bash, kuigi roll on delegeerida (LEAD.md: "Ära tee ise"). Tööriistade nimekiri on luba, nii et otsus: kas lead jääb nii (plaan, ajalugu, commit) või piirata. (otsus)
6. Kontrollimata väited: Copilot "assisted" režiim (0010), "Miljoni tokeni kontekst ... VS Code-is ja CLI-s" (0007), arXiv "may be discarded or allowed to drift" (spec-driven). Enne kasutamist kontrolli allikast.
7. Kviisi nuppudes jäävad md-nimed linkimata (kuus kohta: lessons 0002, 0013, 0015, 0017 ×2, 0021), sest kontroll keelab lingi nupus. Otsus hiljem, kas muuta nupu teksti või jätta. (otsus)
8. Koodiplokkide (`<pre>`) failinimed: 2026-12-27 lisatud 116 linki. Üldised spec-kit nimed lingiti labori näitele cases/0021. Lesson 0005 Java viide: pom.xml ja mvn; Gradle keis lisatud (cases/0005/gradle). Lesson 0027 paevik.py: lähim näide cases/0019 kontekst (nimi erineb). Plan.md glossaris ja plan-template'is lingib malli. Jäi 2 mainimist (kaks c.txt git-väljundis, 0016), jäävad lingitamata. (otsus)
9. Kahtlased jäägid: cases/0018/spec/shipping.py.new (tundub koopia jääk) ja cases/0005/java/kontekst/.settings/*.prefs (Eclipse seaded). Vaatab hiljem. (otsus)
10. 181 case-koodifaili on ainult vaate registris (vaade/index.html), lessonid neid ei nimeta. Jäetud nii (otsus 2026-12-27).
11. Java moderniseerimine: agent `modernizer` (v1.2) ning skillid `java-modernize` (16 kuni 21, v1.2) ja `java25-modernize` (22 kuni 25 erinevused, v1.2) on templates'is (Claude ja Copilot, 2026-12-29). Proovitud mõlemas tööriistas scratch-projektides, faile ei muudetud. Kontrollimata: Copilot mudel (mallis TÄIDA). Otsused 2026-12-29: lesson 0029 praegu ei; keistele lisatud Java 25 variandid (`cases/0005/java25/`, `gradle25/`, testitud JDK 25-ga), Java 21 keised jäävad. Õppelisa: `reference/java-moderniseerimine.html` (referents, mitte lesson), link lessonis 0006 (versioon 15).
12. Java AOT: `reference/java-aot.html` (referents, versioon 2, 2026-12-30; lisatud versioonid 24 kuni 28 ja artikli infot, kinnitamata väited eraldi märgitud). Katsetatud JDK 25 cache: käivitus 63 ms vs 43 ms (sünteetiline rakendus). Kehtivusoht: muudetud JAR samal teel ja vana cache annavad vana koodi vaikselt. Kontrollimata: JEP 483, 514, 515 tekst (openjdk.org 403). Skill `java-aot` tegemata, ootab JEP-teksti kontrolli ja mõõtmise kinnitust. (otsus)
13. Post-quantum: skill `java-pqc` (versioon 1.1, read-only) ja referents `reference/java-pqc.html` (versioon 1). Security agent (versioon 1.2) kasutab skilli. Java faktid katsetatud JDK 21, 25 ja 26 peal. JDK 27 hübriid ainult otsingust. Artikli poliitika ja protsendid kinnitamata. Java 25 on LTS, kaalu projekti CLAUDE.md märkust.

## Mis ei sisaldu (Not included)
- konkreetne plaanifail (specific plan file)
- plaani ulatus (scope)
- AI allikas (AI source: mudel või tööriist)

## Kinnitus (Confirmation)
- kinnitatud: jah, kasutaja, 2026-12-26 (AI-plaani märge)
- "Mis ei sisaldu" loend: ootab kinnitust (pending)
