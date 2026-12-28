# Spec: [FUNKTSIOONI NIMI]

Kuupäev: [KUUPÄEV]  ·  Versioon: 1  ·  Omanik: [NIMI]

## 1. Eesmärk
[Üks lõik: mis muutub ja miks. Ära kirjelda faile ega funktsioone.]

## 2. Kasutajad ja kontekst
- Kasutaja: [kes kasutab]
- Olemas: [mis on juba olemas, mida ei tohi rikkuda]

## 3. Nõuded
Igal nõudel on ID ja see on testitav. Kasuta EARS-vormi:
`WHEN [tingimus või sündmus] THE SYSTEM SHALL [oodatav käitumine]`

- R1. WHEN [tingimus], THE SYSTEM SHALL [käitumine]. Kontroll: [test või käsk]
- R2. WHEN [tingimus], THE SYSTEM SHALL [käitumine]. Kontroll: [test või käsk]
- R3. [Mõõdetav nõue, näiteks: laadib alla X ms N kirjega. Kontroll: [mõõtmiskäsk]]

Ebaselged kohad märgi `[küsi]`. Ära oleta neid.

## 4. Piirangud
- Alati tee: [näiteks: kirjuta testid enne koodi]
- Küsi enne: [näiteks: andmebaasi skeemi muutus]
- Ära tee iial: [näiteks: saladused koodi]

## 5. Edu kriteerium
[Mis peab olema tõsi, et töö on valmis. Käsk või nähtav tulemus.]

Verify-käsk: `[käsk]`

## 6. Mis ei sisaldu
- [Mida selles ülesandes ei tehta]

## 7. Muudatuste logi
- [KUUPÄEV] v1: esimene versioon.
