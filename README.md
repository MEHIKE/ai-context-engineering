# Agentidega arendamine: kontekst, spec ja kontroll

Õppekursus, kuidas teha AI-agendiga arendamine korduvaks ja kontrollitavaks. Kursus õpetab seadistama projekti nii, et agent teab reegleid, järgib plaani ja kontrollib oma tööd. Esimene tee on GitHub Copilot, Claude Code on võrdlus.

Kursuse eesmärk ja edu kriteeriumid on failis `MISSION.md`.

## Miks see kursus on

AI-agent teeb tööd kiiresti, aga ilma selgete reeglite ja kontrollita on tulemus juhuslik. Kursus keskendub kolmele asjale:

- **Kontekst.** Mida agent näeb ja kui palju. Juhendite kihid, konteksti eelarve, sessiooni hügieen.
- **Spec.** Kirjalik kirjeldus enne koodi: plaan, spec ja piirid.
- **Kontroll.** Load, rollid, testid ja kontrollid, mis peavad läbima enne, kui töö loetakse valmis.

Lessonid kontrollitakse enne õpetamist praeguste allikatega. Allikad, nende lugemise staatus ja kuupäev on failis `RESOURCES.md`. Kursus ei ole veel valmis. Avatud punktid on failis `NOTES.md`.

## Kellele

Arendajatele, kes kasutavad AI-agenti igapäevases tööprojektis ja tahavad tulemust, mis on korduv, mitte juhuslik. Kasu on suurim, kui tunned põhitasemel git-i ja terminali.

## Mis on projektis

| Osa | Asukoht | Sisu |
|---|---|---|
| Õppetunnid | `lessons/` | 28 lessonit, 0001 kuni 0028, õppekäigu järjekorras |
| Referentsid | `reference/` | 26 kaarti: mõisted, kontrollnimekirjad, seadistusfailide selgitused |
| Harjutuste näited | `cases/` | Skriptid ja näidisfailid, mida lessonid kirjeldavad. Vt `cases/README.md` |
| Mallid | `templates/` | Vaikeseadistus uuele projektile: juhendid, agendid, skillid. Vt `templates/README.md` |
| Tööriistad | `tools/` | `check_course.py` kontrollib kursust, `md_vaade.py` genereerib vaate |
| Vaade | `vaade/` | Genereeritud HTML-vaade markdown-failidest. Ära muuda käsitsi |
| Avaleht | `index.html` | Kursuse algus ja navigatsioon |
| Allikad | `RESOURCES.md` | Kasutatud allikad, lugemise staatus ja kuupäev |
| Missioon | `MISSION.md` | Eesmärk, edu kriteeriumid, piirangud |
| Ajalugu | `HISTORY.md` | Tehtud muudatuste logi |
| Jätkupunktid | `NOTES.md` | Praegune seis ja avatud küsimused |

## Kuidas alustada

1. Ava `index.html` brauseris. HTML-id avanevad otse, serverit pole vaja.
2. Loe `MISSION.md`, et näha, mida kursus katab ja mida mitte.
3. Alusta lessonist `lessons/0001-luba-on-frontmatter.html` ja mine järjekorras edasi. Eelmine ja järgmine lesson on navigeerimises.

## Kontroll ja hooldus

Kursuse kontroll:

```bash
python3 tools/check_course.py
```

Tulemus peab olema `PROBLEMS: 0`. Skript kontrollib linke, kviise, navigatsiooni ja versioonirida.

Vaate uuendamine pärast markdown-muudatust:

```bash
python3 -m venv .venv
.venv/bin/pip install -r tools/requirements.txt
.venv/bin/python tools/md_vaade.py
```

Igal lessonil ja referentsil on rida `Viimati uuendatud: KUUPÄEV, versioon N`. Iga sisumuudatus tõstab versiooni.

## Harjutused

Näidisskripte käivita oma koopias, mitte originaalkaustas. Näide:

```bash
cp -r cases/0025 /tmp/0025-koopia
cd /tmp/0025-koopia && python3 gate_check.py spec_valmis.md
```

Pytest-näited vajavad `pytest`-i. Java-näite käivitamise detailid on failis `cases/README.md`.

## Litsents

Litsents pole veel määratud.
