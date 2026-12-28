# Migratsioon: [TÄIDA: lühike nimi]

Staatus: [TÄIDA: Draft | Kinnitatud] | Omanik: [TÄIDA] | Versioon: [TÄIDA: 1]

## Eesmärk

[TÄIDA: mis on lõppseis, mõõdetav. Näide: "Rakendus töötab Java 25 ja Spring Boot 4.x peal, kõik testid on rohelised."]

## Mitte-eesmärgid

- [TÄIDA: näiteks "uusi funktsioone ei lisata", "andmebaasi skeemi ei muudeta"]

## Stack

Viide: [TÄIDA: docs/stack/...md]. Vanad ja uued versioonid on tabelis.

## Faasid

| Faas | Sisu | AC | Verify-käsk | Omanik | Staatus |
|------|------|----|-------------|--------|---------|
| 0 Baseline | Build ja testid rohelised praeguse JDK-ga | R0 | [TÄIDA] | [TÄIDA] | [ ] |
| 1 Characterization | Praeguse käitumise lukustamine | R1 | [TÄIDA] | [TÄIDA] | [ ] |
| 2 Java tõus | [TÄIDA: 8 -> 17 -> 21 -> 25] | R2 | [TÄIDA] | [TÄIDA] | [ ] |
| 3 Raamistik | [TÄIDA: Spring Boot kiht] | R3 | [TÄIDA] | [TÄIDA] | [ ] |
| 4 Moodulid | [TÄIDA: moodulite nimed, üks korraga] | R4 | [TÄIDA] | [TÄIDA] | [ ] |
| 5 Lõpp | Vanad teegid eemaldatud, CI roheline | R5 | [TÄIDA] | [TÄIDA] | [ ] |

## Acceptance criteria

- R0: [TÄIDA: build ja testid lõpevad väljumiskoodiga 0 praeguse JDK-ga]
- R1: [TÄIDA: characterization testid katavad endpointid X, Y, Z]
- R2: [TÄIDA: build ja testid lõpevad väljumiskoodiga 0 uue JDK-ga; testide arv ei vähene]
- R3: [TÄIDA: Spring Boot versioon on build-failis fikseeritud]
- R4: [TÄIDA: moodul M töötab uue kihi peal, vana kood on eemaldatud]
- R5: [TÄIDA: koodis ei ole javax.* importe; CI roheline]

Iga AC-l on verify-käsk tabelis. "Valmis" tähendab: verify roheline, AC kaetud, reviewer APPROVE.

## Piirangud

- Alati tee: käivita verify pärast iga muudatust.
- Küsi enne: uue teegi lisamist, API muutmist, versioonihüpet.
- Ära tee iial: testi eemaldamist või keelamist, et verify rohelineks saada.

## Riskid

- [TÄIDA: näiteks "teek X ei toeta Java 25-t", "Testcontainers vajab Dockerit"]

## Otsused (ADR)

- [TÄIDA: docs/decisions/0001-stack.md]
- [TÄIDA: docs/decisions/0002-java-tous.md]

## Muudatuste logi

| Versioon | Kuupäev | Mis muutus | Miks |
|----------|---------|------------|------|
| 1 | [TÄIDA] | Esimene versioon | [TÄIDA] |
