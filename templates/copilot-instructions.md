# Copilot juhised: [TÄIDA projekti nimi]
<!-- Versioon: 1.1, 2026-12-25 -->

Need juhised laaditakse igas Copilot vestluses ja agendis. Kirjuta lühikesi, iseseisvaid lauseid. Ära kirjuta ülesandespetsiifilist juttu. Ära viita välistele juhenditele (nt "järgi styleguide.md"), kirjuta reegel ise.

## Projekt
- [TÄIDA] Mis see on, üks lause.
- [TÄIDA] Keeled, raamistikud ja versioonid, ainult need, mis on vaieldavad.
- [TÄIDA] Arhitektuur: kolm kuni viis lauset põhikihtidest ja nende suhtlusest.

## Ehitus ja testid
Käivita need enne muudatuse lõpetamist. Alati:

- Paigaldus: `[TÄIDA]`
- Ehitus: `[TÄIDA]`
- Kõik testid: `[TÄIDA]`
- Üks test: `[TÄIDA]`
- Lint ja vormindus: `[TÄIDA]`

## Kataloogid
- [TÄIDA] `kaust/`: mis seal on.
- [TÄIDA] Failid, mida ei muudeta käsitsi (genereeritud, migratsioonid): `[TÄIDA]`.

## Kodeerimisreeglid
- [TÄIDA] Reegel ja põhjus, üks rida. Alati kirjuta reegel käskiva vormina.
- [TÄIDA] Vana muster, mida uus kood ei tohi kopeerida, ja miks.

## Töö piir
- Muuda ainult seda, mida palutakse. Muu märgatud töö lisa vastuse lõppu loendina.
- Näita käskude väljundit. Kui miski ebaõnnestus, ütle, mis ebaõnnestus.

- Ülevaataja (`reviewer`) käivitatakse alati puhtas kontekstis, uue alamagendina või eraldi sessioonina, ja soovitavalt erineva mudeliga kui implementer.

## Piirangud
- Saladused ei kuulu siia. Need on `.env`-is, mida ei commit'ita.
- Ära lisa ega uuenda sõltuvusi ilma küsimata. Enne versioonimuutust käivita ehitus ja testid ning kontrolli ühilduvust failis `docs/stack.md`.
- Turvaalert (Dependabot, Trivy) on eraldi muudatus, ära paranda seda koos muu tööga. Alertide läbivaatuseks kasuta skilli `dependency-review`.
- [TÄIDA] Mida ei tohi teha ilma küsimata, näiteks push, deploy või kustutamine.
