# Plaan: [PEALKIRI]

Fail: `docs/plans/AAAA-KK-PP-lühinimi.md`. Kuupäev: [KUUPÄEV]. Versioon: 1. Staatus: mustand, kinnitatud, valmis või katkestatud.

Pilet: [PILETI-ID], pileti versioon: [N] (`docs/tickets/[PILETI-ID].md`). Kui pilet ei ole, kustuta rida.

Muudatused: kinnitatud plaani muutmisel tõsta versioon ja lisa rida [versioon, kuupäev, mis muutus].

## Eesmärk
[Üks lõik: mis muutub ja miks.]

## Tee ja põhjus
[kontekstipõhine / bugi / spec-driven] ja põhjus ühe reaga.

## Edu kriteerium
[Mis peab olema tõsi, et töö on valmis. Käsk või nähtav tulemus.]

## Eeldused ja otsused
- [Eeldus] (kinnitatud: jah või ei)

## Piirjuhud ja testid
Iga AC kohta vähemalt üks piirjuht ja test. Integratsioonitest, kui AC puudutab mitut kihti (andmebaas, API, failid, moodulid). Plaan on puudulik, kui piirjuht või vajalik integratsioonitest puudub.

| AC | Piirjuht (mis võib valesti minna) | Test | Tase |
|----|-----------------------------------|------|------|
| [AC 1] | [tühi sisend] | [testi nimi] | unit |
| [AC 1] | [puuduv väärtus, tõstutundlikkus] | [testi nimi] | unit |
| [AC 2] | [mitme kihi tee: andmed, API, vastus] | [testi nimi] | integratsioon |

## Omanikud
Üks fail, üks omanik. Lubamatud muudatused kontrollib `tools/check-owners.sh`.

| Fail | Omanik (agent) | Märkus |
|------|----------------|--------|
| `[fail]` | implementer | ainult see agent muudab seda |

## Sammud
Vorm: `- [ ] S1 [samm] → omanik: [agent] → verify: [käsk]`. Valmis: `- [x] COMPLETED [kuupäev] S1 ...`. Ebaõnnestunud: `- [!] FAILED S1 ...`.

- [ ] S1 [Samm] → omanik: [agent] → verify: [käsk või nähtav tulemus]
- [ ] S2 [Samm] → omanik: [agent] → verify: [käsk]

## Edenemine
Järgmine samm: [S1]
Viimati: [kuupäev, samm, verify tulemus]

## Riskid
- [Risk] → [kuidas kontrollitakse]

## Mis ei sisaldu (Not included)
- [Mida selles ülesandes ei tehta]

## Kinnitus (Confirmation)
[Kinnitaja, kuupäev, plaani versioon. Kui puudub, jäta tühjaks. Arendust ei alustata ilma selleta.]

## Tulemus
- Otsus: [kontekstipõhine / bugi / spec-driven] ja põhjus.
- Failid: [fail, loodud või muudetud, mis tehti]
- Verify: [käsk ja tulemus]
- Ülevaade: [APPROVE või CHANGES REQUESTED, ringide arv]
- Ajakulu: [etapp ja aeg], kokku: [aeg, ilma kinnituse ootamiseta]
- Mudel: [etapp: mudel]
- Tokenid: [kui teada, muidu "ei ole teada"]
- Käivitamine: [käsud `docs/stack.md`-st]
- Küsimused: [küsi-punktid või "puuduvad"]
