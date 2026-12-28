# Genereeritud näitefailid

Need failid näitavad, mida tööriist või agent sinu repos loob. Lessonid viitavad neile, et sa näeksid, mis tekib. Sinu repo fail võib olla teistsugune.

Miks sisu ei ole kõigil sama:
- generaatori versioon (spec-kit 1.5.1 ja hilisem võivad erineda),
- agent või mudel, kes käivitab (Copilot, Claude),
- repo seis (kas git on, kas `specs/` juba on, milline stack on),
- sinu valikud: presetid ja project-local overrides (`.specify/templates/overrides/`).

Mida teha: ava oma repo genereeritud fail ja võrdle näitega. Erinevus ei ole viga, aga pead teadma, miks see on. Kohandus käib overrides'i kaudu, mitte genereeritud faili muutmisega (vt õppetund 0024).

Mis on näide: failid on kirjutatud kursuse jaoks. Need ei ole spec-kit'i ega agendi originaalväljund. Päris käsk ja väljund on kirjeldatud lessonis ja katsete registris (`reference/katsetused.html`).

Kaustad:
- `spec-kit/`: spec-kit'i failid (feature.json, init-options.json, create-new-feature.sh). Näide: `.specify/init-options.json` sisaldab ainult välja, mida lesson 0021 kirjeldab. Päris fail on suurem.
- `harness/`: initializer-agendi `init.sh`. Sisu sõltub stackist. See näide on Python.
