# CLAUDE.md, Agentidega arendamine: kontekst, spec ja kontroll (õppekursus)

Õppekaust. Ära muuda sellest kaustast teiste projektide faile.

- Alusta `NOTES.md` osast "Jätkupunktid". Seal on praegune seis ja avatud punktid.
- Mission: `MISSION.md`. Allikad: `RESOURCES.md`. Lessonid: `lessons/`. Kaardid: `reference/`.
- Õppematerjal on eesti keeles. Tehnilised terminid jäävad inglise keelde.
- Enne õppetunni kirjutamist kontrolli väited elavast allikast ja märgi allika nimi ning kuupäev.
- Dokumentides ei kasutata pikki kriipse. Pärast muudatusi käivita `python3 tools/check_course.py`.
- Copilot on esimene tee, Claude on võrdlus.
- Enne `MISSION.md` muutmist küsi kasutajalt kinnitust.
- Iga juhend, mall ja agendi- või skillifail kannab versiooni või kuupäeva. Sisu muutmisel tõsta versioon.
- Õppetunni 'Edasi lugemiseks' ei linki eelmist õppetundi. Eelmine ja järgmine on navigeerimises (sticky riba ja 'Järgmine õppetund'). `check_course.py` kontrollib.
- Iga HTML leht (index, õppetund, referents) laadib `assets/style.css`, `assets/kujundus.js` (head) ja `assets/nav.js` (enne `</body>`). Uue lehe tegemisel kopeeri päis ja jalus olemasolevalt lehelt. `check_course.py` kontrollib nav.js-i.
