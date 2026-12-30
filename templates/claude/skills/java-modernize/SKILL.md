---
name: java-modernize
description: Käi Java koodi läbi ja leia kohad, kus moodne Java (16 kuni 21) teeb koodi lühemaks ja selgemaks. Kasuta, kui küsitakse koodi moderniseerimist, refaktorit uuele Java versioonile või ülevaadet, mida moodsamaks teha. Ei muuda faile.
---

# java-modernize

Eeldus: projektis on `pom.xml` või `build.gradle` (või `build.gradle.kts`) ja Java-failid. Skill ei muuda faile. Muudatuse teeb implementer ja testid käivitab verify.

## 1. Sihtversioon

Leia Java versioon:
- Maven: `maven.compiler.release`, `<release>` või `maven.compiler.source`.
- Gradle: `java { toolchain { languageVersion = ... } }` või `sourceCompatibility`.

Versiooni ei leitud? Ütle see. Jätka 16+ soovitustega ja märgi 21-only soovitused eraldi.

## 2. Mustrid

| Vana muster | Uus muster | Versioon | Allikas |
|---|---|---|---|
| `instanceof` ja järel käsitsi cast: `((Card) o).token()` | `if (o instanceof Card c)` | 16 | JEP 394 |
| Andmeklass: väljad, getterid, `equals`, `hashCode`, `toString` käsitsi | `record` | 16 | JEP 395 |
| `switch` lause, mis määrab väärtuse `break`-idega | switch expression: `case X -> ...` | 14 | JEP 361, allikas ei kontrollitud |
| Tüübi järgi `if-else` ahel `instanceof`-idega | `switch (x) { case Card c -> ... }` | 21 | JEP 441 |
| `case Card c` ja sees `if (c.amount() > LIMIT)` | guard: `case Card c when c.amount() > LIMIT ->` | 21 | JEP 441 |
| Kahe tüübi `switch` koos `default`-iga | sealed liides ja switch ilma `default`-ita | 17 (sealed), 21 (switch) | JEP 409, JEP 441 |
| `record` väljade käsitsi lahtivõtmine | record pattern: `case Card(var amount, var token) ->` | 21 | JEP 440 |
| `list.get(list.size() - 1)`, `list.get(0)` | `list.getLast()`, `list.getFirst()` | 21 | JEP 431, erindi tüüp muutub, vt lõksud |
| `+` konkatenatsioon mitmerealise teksti jaoks | text block `"""..."""` | 15 | JEP 378 |

## 3. Lõksud

Kontrollitud `javac` 21 ja 17 peal (2026-12-29):

- **`default` peidab uue tüübi.** Kui `default` on olemas, kompileerub kood ka pärast uue `record`-i lisamist, ja uus tüüp läheb vaikeharusse. Ilma `default`-ita annab kompilaator: `the switch expression does not cover all possible input values`. Sealed tüübil eelista switchi ilma `default`-ita.
- **Guardi järjekord.** Üldine `case Card c ->` enne `case Card c when ... ->` annab: `this case label is dominated by a preceding case label`. Järjekord on sinu vastutus, kui kaks guardi on üksteise kõrval.
- **`null` ei sobi pattern switchi.** Väärtusel `null` viskab switch `NullPointerException`. Valideeri sisendis või lisa `case null`.
- **Versioon.** Pattern switch ei kompileeru `--release 17` peal: `patterns in switch statements are not supported in -source 17`. Enne soovitust vaata sihtversiooni.
- **Tühi kollektsioon.** `list.get(list.size() - 1)` viskab tühjal listil `IndexOutOfBoundsException`, `getLast()` viskab `NoSuchElementException`. Kui kood või test püüab erindit, on muudatus `testi vaja`. (Kontrollitud `java --source 21` peal, 2026-12-29.)
- **Text block muudab väärtust.** Kui reavahetused jäävad, lisanduvad `\n`-id ja sisu on teine. Säilita sama tekst, lõpeta read `\`-ga, või märgi muudatus `testi vaja`.

Kontrollimata (blogi seisukoht):

- Sealed ei sobi alati. Kui teised tiimid või pluginad lisavad tüüpe või iga haru on suur, jäta Strategy klassid alles.
- JSON (Jackson): sealed liides vajab tüübi infot (`@JsonTypeInfo`).

## 4. Protsess

1. Leia sihtversioon (punkt 1).
2. Otsi mustreid: `instanceof`, `default`, `size() - 1`, `break` switchides, pikad `+` stringid, andmeklassid, mille väljad on ainult getterid. Kui kasutaja piiras failid või diffi, otsi ainult neist.
3. Iga leid märgi: fail ja rida, praegune kood, soovitus, versioon, risk:
   - `ohutu`: sama käitumine, muutub ainult kuju.
   - `testi vaja`: muudab haru, `null` käsitlust, erindi tüüpi, stringi väärtust või järjekorda.
   - `ettepanek`: muudab avalikku API-d või ulatust. Ei tee ise, ainult kirjeldab.
4. Grupeeri. Ohutud ees. Üks muster korraga.
5. Vasta tabeliga (fail:rida, praegu, soovitus, versioon, risk). Lõpeta: "Järgmine samm: implementer rakendab ühe grupi, verify käivitab testid."

## Reeglid

- Moderniseerimine ei tohi käitumist muuta. Kui soovitus seda muudab, märgi `testi vaja`.
- Üks muster, üks grupp. Ära soovita kõike korraga.
- Ära lisa uusi funktsioone ega bugi- ja turvaleide, mida ei palutud. Need on reviewer'i töö.

<!-- Versioon: 1.2, 2026-12-29 -->
