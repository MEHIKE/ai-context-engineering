# AGENTS.md
<!-- Versioon: 1.3, 2026-12-26 -->

Copilot CLI juhend tööprojektile. Koduprojektis kasuta CLAUDE.md-d. Hoia alla 200 rea. Kirjuta ainult see, mida koodist ei tuleta.

## Projekt
- [TÄIDA] Mis see on, üks lause.
- [TÄIDA] Tehnoloogiad ja versioonid, ainult need, mis on vaieldavad.

## Käsud
- Paigaldus: `[TÄIDA]`
- Käivitus: `[TÄIDA]`
- Kõik testid: `[TÄIDA]`
- Ühe testi käivitus: `[TÄIDA]`
- Lint ja vormindus: `[TÄIDA]`
- Ehitus: `[TÄIDA]`

## Töö piir
- Tee ainult see, mida palutakse. Muu märgatud töö lisa vastuse lõppu loendina ja ära tee seda.
- Muudetud osa testid käivita iga muudatuse järel. Kogu komplekt käivita üks kord lõpus. Ära käivita uuesti läbinud teste, kui ei palu.
- Raskesti taasesitatav viga või riskantne muudatus (migratsioon, andmed): kontrolli nii palju, kui vaja.
- Näita väljundit. Kui miski ebaõnnestus, ütle, mis ebaõnnestus.

## Reeglid
- [TÄIDA] Reegel ja põhjus, üks rida.

- Ülevaataja (`reviewer`) käivitatakse alati puhtas kontekstis, uue alamagendina või eraldi sessioonina, ja soovitavalt erineva mudeliga kui implementer.

## Stiil ja vorming

Reviewer kontrollib diffi nende reeglite vastu. Reegel, mis on siin kirjas, on leid. Juhtum, mida reegel ei kata, on märkus. Näide on Java. Kui projekt ei ole Java, asenda see jaotis.

### Koodi stiil ja parimad tavad
- Andmete kandja (DTO, väärtusobjekt, API vastus) on Java 16+ `record`. Olemasolev klass, mis on ainult andmete kandja, muudetakse recordiks, kui kasutus seda lubab. JPA `@Entity` jääb klassiks.
- Uues koodis `jakarta.*` importid, mitte `javax.*`.
- Viga ei neelata. Tühi `catch` ja `e.printStackTrace()` ei ole lubatud. Viga logitakse või visatakse edasi.
- Nimetused: klass `PascalCase`, meetod ja muutuja `camelCase`, konstant `UPPER_SNAKE_CASE`.
- Ei kasutata tärnimporti (`import x.*`).
- Kommentaar selgitab, miks, mitte mida. Ilmse koodi kohta kommentaari ei lisata.

### Vorming
- Rea pikkus: soovitus 120 märki. Pikem rida on lubatud, kui see on loetavam (nt pikk string või URL), kuid mitte üle 140 märgi. Üle 140 on leid.
- Üks avaldus rea kohta.
- Meetodil, millel on enam kui 2 parameetrit, on iga parameeter eraldi real, alates esimesest. Avav sulg jääb meetodi nime järele.
- Kui parameetreid on enam kui 3, kaalu builderit või parameetriobjekti (`record`). Builder sobib siis, kui osa väärtusi on valikulised.
- Vorming järgib projekti formaatijat. Muid ridu ümber ei vormindata, kui ülesanne neid ei puuduta.

Näide, meetod 3 parameetriga (üle 2, seega iga oma real):

```java
Tellimus loo(
        String kliendiId,
        String toode,
        int kogus) {
```

## Kohad, mis koodis eksitavad
- [TÄIDA] Vana muster, mida uus kood ei tohi kopeerida, ja miks.

## Otsused, mis ei ole koodis
- [TÄIDA] Näiteks veavalide käsitlus, deploy, migratsioonide ülevaatus.

## Kus on olek
- Praegune töö: `tasks/todo.md`
- Tehtud töö: `HISTORY.md`
- Plaanid: `docs/plans/`
- Üleandmine: `docs/handover.md`

## Piirangud
- Saladused ei kuulu siia. Need on `.env`-is, mida ei commit'ita.
- Ära lisa ega uuenda sõltuvusi ilma küsimata. Enne versioonimuutust käivita ehitus ja testid ning kontrolli ühilduvust failis `docs/stack.md`.
- Turvaalert (Dependabot, Trivy) on eraldi muudatus, ära paranda seda koos muu tööga. Alertide läbivaatuseks kasuta skilli `dependency-review`.
- [TÄIDA] Mida agent ei tohi teha ilma küsimata, näiteks push, deploy või kustutamine.
