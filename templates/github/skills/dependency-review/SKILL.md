---
name: dependency-review
description: Käi läbi sõltuvuste turvaalertid (Dependabot, Trivy). Iga alert saab otsuse ja ühilduvuse kontrolli. Kasuta, kui alert on avatud või skaneerimine näitab riskantset sõltuvust.
---
<!-- Versioon: 1.1, 2026-12-25 -->

# dependency-review

Eeldus: `docs/stack.md` on olemas ja ehituse ning testide käsud töötavad.

1. Kogu alertid. Dependabot: `[TÄIDA: alertide päringu käsk või GitHub Security vaade]`. Trivy: `[TÄIDA: skaneerimise käsk, nt trivy fs .]` või CI artefakt. Kirjuta nimekiri: pakett, praegune versioon, soovitatud versioon, raskusaste.
2. Liigita iga alert. Otsene või kaudne sõltuvus? Kas kasutame haavatavat funktsiooni? Kas soovitatud versioon on major?
3. Ühilduvus: loe `docs/stack.md`. Kui uus versioon nõuab uuemat keelt, raamistikku või teist sõltuvust, peata ja küsi.
4. Uuenda üks sõltuvus korraga, eraldi muudatusena.
5. Käivita ehitus ja testid: `[TÄIDA: ehituse käsk]`, `[TÄIDA: testide käsk]`. Kui miski ebaõnnestub, pööra muudatus tagasi ja ütle, mis ebaõnnestus.
6. Skaneeri uuesti: `[TÄIDA: skaneerimise käsk]`. Alert peab kaduma.
7. Vasta tabeliga: alert, otsus (uuendatud, jäetud, küsi), kontroll (väljund).

Reeglid:

- Major-versiooni ei uuenda ilma küsimata.
- Ära vaigista alertit seadistusega ilma põhjuseta.
- Üks alert või üks sõltuvus korraga.
- Kui ühilduvus pole selge, ära arva. Küsi.

Lõpus: kirjuta `HISTORY.md`-sse üks rida, mis uuendati ja miks.
