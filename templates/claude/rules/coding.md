# Kodeerimise reeglid
<!-- Versioon: 1.3, 2026-12-26 -->

Kursuse näidisreeglid. Kopeeri struktuur, mitte sisu.

- Muuda ainult seda, mis ülesandes on. Muu kood jääb samaks.
- Ära lisa sõltuvusi ilma küsimata.
- Enne lõpetamist käivita testid ja vaata väljundit.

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
