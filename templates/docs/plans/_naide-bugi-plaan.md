# Plaan: päevikukirjete järjekord (BUG-7, NÄIDE)

Fail: `docs/plans/2026-12-24-BUG-7.md`. Kuupäev: 2026-12-24. Versioon: 1. Staatus: mustand.
Pilet: BUG-7, pileti versioon: 1 (`docs/tickets/BUG-7.md`).

## Tee ja põhjus
Bugi. Üks fail, AC on kirjas, risk madal. Esmalt test, mis reprodutseerib vea.

## Eesmärk
Päevikukirjed tulevad kuupäeva järgi kasvavalt, ka siis, kui neid lisatakse vales järjekorras.

## Edu kriteerium
Mõlemad testid (AC 1 ja AC 2) on rohelised ja `docs/stack.md` ehitus läbib.

## Kavandatud failid
| Fail | Loodav või muudetav | Mis muutub |
|------|---------------------|------------|
| `tests/test_paevik.py` | loodav | Kaks testi: AC 1 (kuupäeva järgi kasvavalt), AC 2 (sama kuupäev säilitab lisamise järjekorra) |
| `src/paevik.py` | muudetav | `kirjed()` tagastab kirjed kuupäeva järgi sorteerituna |

## Piirjuhud ja testid
| AC | Piirjuht | Test | Tase |
|----|----------|------|------|
| 1 | Kirjed lisatud tagurpidi, mitu erinevat kuupäeva | `test_kirjed_kuupaeva_jargi_kasvavalt` | unit |
| 1 | Tühi päevik | `test_tuhi_paevik` | unit |
| 2 | Sama kuupäev, mitu kirjet | `test_sama_kuupaev_sailitab_jarjekorra` | unit |

Integratsioonitest ei ole vajalik. AC puudutab ühte funktsiooni (`kirjed()`) ühes failis, mitut kihti ei ole.

## Sammud (pärast kinnitust)
- [ ] S1 Kirjuta testid, piirjuhud esimesena → verify: `python3 -m unittest discover -s tests -q`, AC 1 ebaõnnestub
- [ ] S2 Paranda `kirjed()` → verify: sama käsk, `Ran 2 tests ... OK`
- [ ] S3 Ehitus → verify: `python3 -m compileall -q src`

## Edenemine
Järgmine samm: S1
Viimati: ei ole alustatud

## Riskid
- Sorteerimine peab olema stabiilne, muidu AC 2 katkeb. Python `sorted` on stabiilne.

## Mis ei sisaldu (Not included)
- Muud päeviku funktsioonid.

## Kinnitus (Confirmation)
Puudub. Ootab ülevaadet ja kinnitust.

## Tulemus
Ootab kinnitust. Arendust ei ole tehtud.
