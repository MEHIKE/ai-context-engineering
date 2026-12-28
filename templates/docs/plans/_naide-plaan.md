# Plaan: päevikukirjete otsing (NAIDE-101, NÄIDE)

Fail: `docs/plans/2026-12-24-NAIDE-101.md`. Kuupäev: 2026-12-24. Versioon: 1. Staatus: mustand.
Pilet: NAIDE-101, pileti versioon: 2 (`docs/tickets/NAIDE-101.md`).

Muudatused:

- 1, 2026-12-24: esimene mustand. Otsus spec-driven. Spec on loodud, kood ei ole tehtud.

## Eesmärk
Päevikukirjete otsing märksõna ja kuupäevavahemiku järgi.

## Tee ja põhjus
Spec-driven, lühike spec. Põhjus: uus funktsioon, AC 1-3 on testitavad.

## Piirjuhud ja testid
Näide. AC-de täpne sisu on specis. Piirjuhud kirjutatakse enne koodi. Integratsioonitest on vajalik, sest AC puudutab salvestust ja otsingut koos.

| AC | Piirjuht | Test | Tase |
|----|----------|------|------|
| 1 | Tühi märksõna | `test_tuhi_marksona` | unit |
| 1 | Suur ja väike täht, ümbritsevad tühikud | `test_marksona_tostutundlik` | unit |
| 2 | Vahemik, kuhu ühtegi kirjet ei jää | `test_vahemik_ilma_kirjeteta` | unit |
| 1-3 | Lisa kirjed, otsi märksõna ja vahemikuga, kontrolli tulemust | `test_otsing_integratsioon` | integratsioon |

## Sammud (pärast kinnitust)
- [ ] S1 Kinnita spec (`docs/specs/paeviku-otsing.md`), vasta R4 ja R5 küsimustele
- [ ] S2 Kirjuta testid R1-R3 järgi, piirjuhud esimesena → verify: testid punased enne koodi
- [ ] S3 Implementeeri otsing → verify: `python3 -m unittest discover -s tests -q` roheline
- [ ] S4 Ehitus → verify: `python3 -m compileall -q src`

## Edenemine
Järgmine samm: S1
Viimati: spec loodud, kood ei ole alustatud

## Kinnitus (Confirmation)
Puudub. Spec ootab ülevaadet ja R4, R5 vastuseid.

## Tulemus
- Otsus: spec-driven. Põhjus: uus funktsioon, testitav AC.
- Failid: `docs/specs/paeviku-otsing.md` (loodud). Kood: ei ole tehtud, ootab spec kinnitust.
- Käivitamine: pärast kinnitust `python3 -m unittest discover -s tests -q` (testid), `python3 -m compileall -q src` (ehitus).
- Küsimused: R4, R5.
