# Spec: päevikuotsing (MEIE ILLUSTRATSIOON, mitte tööriista väljund)

Kuupäev: 2026-12-23  ·  Versioon: 2  ·  Omanik: [NIMI]

## 1. Eesmärk
Päeviku kasutaja leiab kirjeid otsingusõna ja kuupäevavahemiku järgi. Praegu pole otsingut, seega kasutaja kerib kogu päeviku läbi.

## 2. Kasutajad ja kontekst
- Kasutaja: päeviku omanik, ühe kasutajaga.
- Olemas: päevikukirjed on CSV-failis. Lugemine töötab. Kuvamine on tabelivaade.
- Ei tohi rikkuda: olemasolevat tabelivaadet ja CSV-formaati.

## 3. Nõuded
- R1. WHEN kasutaja sisestab otsingusõna ja kuupäevavahemiku, THE SYSTEM SHALL kuvada vastavad kirjed kuupäeva järgi kasvavalt. Kontroll: test `test_search_sorted`.
- R2. WHEN otsingusõna on tühi, THE SYSTEM SHALL kuvada teate "Sisesta otsingusõna" ega tee päringut. Kontroll: test `test_empty_query`.
- R3. WHEN otsing ei leia ühtegi kirjet, THE SYSTEM SHALL kuvada teate "Tulemusi ei leitud". Kontroll: test `test_no_results`.
- R4. WHEN kuupäevavahemik on tagurpidi (algus pärast lõppu), THE SYSTEM SHALL kuvada veateade "Algus peab olema enne lõppu". Kontroll: test `test_reversed_range`.
- R5. Loend laeb alla 500 ms 1000 kirjega. Kontroll: `[mõõtmiskäsk]`.

Ebaselged kohad:

- Kas otsing on tõstutundlik? [küsi]
- Kas kuupäevavahemik on kaasav (lõpupäev kaasa)? [küsi]

## 4. Piirangud
- Alati tee: kirjuta testid enne koodi. Ära muuda CSV-formaati.
- Küsi enne: uue sõltuvuse lisamine.
- Ära tee iial: otsing ei tohi kirjutada CSV-faili.

## 5. Edu kriteerium
Kõik testid R1-R4 on rohelised ja R5 mõõtmine on alla 500 ms.

Verify-käsk: `[testikäsk]`, mõõtmine: `[mõõtmiskäsk]`

## 6. Mis ei sisaldu
- Täisteksti otsing (ainult otsingusõna ja kuupäev).
- Otsingutulemuste eksport.
- Kasutajate vaheline otsing.

## 7. Muudatuste logi
- 2026-12-23 v1: esimene versioon, R1-R3.
- 2026-12-23 v2: lisatud R4 ja R5 ning kaks [küsi] kohta. Versioon 2 on see, mida kasutame lõplikult.
