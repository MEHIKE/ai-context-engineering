# Harjutuste näitekaustad

Iga kaust vastab lessonile (0005 kuni 0028) ja sisaldab skripte ning näidisfaile, mille väljundeid lesson kirjeldab. Kaustad on näited, mitte kursuse kood.

- Käivita skript selle kausta seest, kuhu ta kuulub, näiteks `cd cases/0025 && python3 gate_check.py spec_valmis.md`.
- Pytest-näited vajavad `pytest`-i (`python3 -m pytest -q`).
- Java keisi (`0005/java/`) käivita Maveniga koopias: `mvn -q -s settings-tyhi.xml verify`. Fail `settings-tyhi.xml` on tühi Maveni seadistus, mis ei kasuta kohalikku mirror'it. Tavaline `mvn -q verify` võib ebaõnnestuda, kui `~/.m2/settings.xml` viitab mirror'ile, mis pole kättesaadav.
- Lesson 0005 keis on kahes build-tööriistas: `0005/java/` (Maven, `mvn -q verify`) ja `0005/gradle/` (Gradle, `./gradlew check`). Gradle wrapperi `gradle-wrapper.jar` on binaarfail, seda vaates ei ole.
- Java 25 variandid on `0005/java25/` (Maven) ja `0005/gradle25/` (Gradle). Kood on sama, sihtversioon `release 25`. Java 21 keised jäävad samaks. Testitud JDK 25-ga (2026-12-29): Maven kolm varianti ja Gradle kolm varianti läbisid.
- Git-näited (0016, 0023) on kopeeritud ilma `.git` kaustata. Enne käivitamist tee kaustas `git init && git add -A && git commit -m init`. 0016 worktree-näited vajavad lisaks `git worktree add` käske, mida siit ei taasta.
- Muuda oma koopiat, mitte seda kausta.
