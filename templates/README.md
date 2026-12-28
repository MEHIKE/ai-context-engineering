# Mallid

See kaust on vaikeseadistus. Kopeeri sealt, mida vajad, uue projekti või repo juurde, ja täida `[TÄIDA]` kohad. Ära kopeeri kõike korraga. Vali oma tööriista järgi.

## Neli viisi, kuidas fail projektis käitub

Tabelis on iga faili juures veerg "Kuidas":

- **Kopeeri ja täida.** Projektile omane fail. Täida `[TÄIDA]` kohad.
- **Kopeeri.** Fail jääb samaks, kopeeri nagu on. Muudad ainult siis, kui reegel muutub.
- **Kopeeri mallina.** Mall `_template` või `-template`. Iga ülesande või funktsiooni jaoks teed uue faili mallist.
- **Töö käigus muutub.** Kopeeri algseisuna. Sisu kirjutatakse iga tööga üle või lisatakse juurde. Ajalugu on Gitis.
- **Ära kopeeri.** Näide või juhend, mis kuulub kursusele.

Nimetamine: `_template` on mall, `_naide` on näide, `-template` on mall (nt `migratsioon-template.md`).

## Tööprojekt (ainult Copilot lubatud)

Kopeeri:

- `copilot-instructions.md` → `.github/copilot-instructions.md` (kopeeri ja täida, vaikimisi)
- `AGENTS.md` → projekti juur (ainult siis, kui vajad Copilot CLI-d või teisi tööriistu, mis seda loevad)
- `github/agents/` → `.github/agents/` (kõik agendid, kopeeri)
- `github/skills/` → `.github/skills/` (kopeeri)
- `docs/lead/LEAD.md`, `docs/handover.md`, `docs/plans/_template.md`, `docs/specs/_template.md`, `docs/specs/migratsioon-template.md`, `docs/stack/_template.md` → `docs/` (vt tabel)
- `tasks/todo.md`, `HISTORY.md` → algseisuna (vt tabel)
- `tools/check-owners.sh`

Ära kopeeri: `claude/`, `CLAUDE.md`, `docs/specs/_naide-paeviku-otsing.md`, `README.md`. Tööprojektis Claude-i failid ei ole lubatud.

## Koduprojekt (Claude põhiselt)

Kopeeri:

- `CLAUDE.md` → projekti juur (kopeeri ja täida)
- `claude/agents/` → `.claude/agents/` (kopeeri)
- `claude/skills/` → `.claude/skills/` (kopeeri)
- `docs/lead/LEAD.md`, `docs/handover.md`, `docs/plans/_template.md`, `docs/specs/_template.md`, `docs/specs/migratsioon-template.md`, `docs/stack/_template.md` → `docs/` (vt tabel)
- `tasks/todo.md`, `HISTORY.md` → algseisuna (vt tabel)
- `tools/check-owners.sh`

Ära kopeeri: `docs/specs/_naide-paeviku-otsing.md`, `README.md`. Kui kasutad ka Copilot-i, kopeeri lisaks `github/` ja `copilot-instructions.md`. `AGENTS.md` lisa ainult siis, kui vajad.

Märkus: kopeeri `docs/` failide kaupa, mitte kausta tervikuna. Näidisfail on seal sees.

Märkus: Copilot CLI loeb projekti skille ka kaustadest `.claude/skills/` ja `.agents/skills/` (kontrollitud 2026-12-23, create-skills leht). Kui kasutad mõlemat tööriista samas repos, on Claude skill ka Copilot-ile nähtav.

## Tekib töö käigus (ära kopeeri)

- `docs/plans/AAAA-KK-PP-lühinimi.md`: iga ülesande plaan, mallist `docs/plans/_template.md`.
- `docs/specs/<funktsioon>.md`: iga funktsiooni spec, mallist `docs/specs/_template.md`. Migratsioon: `docs/specs/migratsioon-template.md`.
- `docs/decisions/NNNN-teema.md`: ADR-id. Lead või architect loob need töö käigus, mallist `docs/decisions/_template.md`.

## Spec-kit projekt (valikuline)

Kopeeri `workflows/` projekti juurde. Asenda `run` väärtused oma verify-käskudega (sama, mis `CLAUDE.md` või `AGENTS.md` käskude jaotises). Näidis on Node ja TypeScript projekti jaoks.

Käivita: `specify workflow run workflows/verify-gate.yml`. Käsk ei kasuta agenti ega krediite. Valmis on siis, kui run lõpeb `completed` ja review on OK.

## Failid

| Fail | Mis see on | Kellele | Kuidas |
|------|------------|---------|--------|
| `copilot-instructions.md` | Vaikimisi Copilot juhend (GitHub.com Chat, IDE, CLI, agendid). Kopeeri `.github/copilot-instructions.md`-ks | tööprojekt | kopeeri ja täida |
| `AGENTS.md` | Juhend Copilot CLI-le ja teistele tööriistadele, mis seda loevad. Kopeeri ainult siis, kui vajad | tööprojekt | kopeeri ja täida, kui vajad |
| `CLAUDE.md` | Juhend Claude Code-ile | koduprojekt | kopeeri ja täida |
| `claude/agents/lead.md` | Lead agent, juhib tsüklit | Claude | kopeeri |
| `claude/agents/implementer.md` | Muudab ühe piiritletud osa, worktree'is | Claude | kopeeri |
| `claude/agents/reviewer.md` | Ülevaataja, ei muuda faile | Claude | kopeeri |
| `claude/skills/verify/SKILL.md` | Käivitab verify-käsud ja näitab väljundit | Claude | kopeeri |
| `claude/skills/dependency-review/SKILL.md` | Sõltuvuste turvaalertide läbivaatus: otsus, ühilduvus, ehitus ja testid | Claude | kopeeri |
| `claude/skills/ticket-plan/SKILL.md` | Pileti põhjal lahendus: valib tee, teeb muudatused ja testid, kirjutab tulemuse (failid, käivitamine). Spec-driven peatub enne koodi | Claude | kopeeri |
| `claude/skills/naide/SKILL.md` | Näiteskill: SKILL.md struktuur (frontmatter, juhend, versioon). Ei tee midagi projektis | Claude | ära kopeeri, vaata näitena |
| `github/agents/lead.agent.md` | Lead custom agent | Copilot | kopeeri |
| `github/agents/implementer.agent.md` | Muudab ühe piiritletud osa | Copilot | kopeeri |
| `github/agents/reviewer.agent.md` | Ülevaataja, ei muuda faile | Copilot | kopeeri |
| `github/skills/verify/SKILL.md` | Käivitab verify-käsud ja näitab väljundit | Copilot | kopeeri |
| `github/skills/dependency-review/SKILL.md` | Sõltuvuste turvaalertide läbivaatus: otsus, ühilduvus, ehitus ja testid | Copilot | kopeeri |
| `github/skills/ticket-plan/SKILL.md` | Pileti põhjal lahendus: valib tee, teeb muudatused ja testid, kirjutab tulemuse (failid, käivitamine). Spec-driven peatub enne koodi | Copilot | kopeeri |
| `github/skills/naide/SKILL.md` | Näiteskill: SKILL.md struktuur (frontmatter, juhend, versioon). Ei tee midagi projektis | Copilot | ära kopeeri, vaata näitena |
| `claude/agents/analyst.md` | Muudab soovi nõueteks ja acceptance criteria'ks, kirjutab spec'i | Claude | kopeeri ainult vajadusel |
| `claude/agents/architect.md` | Teeb otsused enne koodi: moodulid, liidesed, andmemudel. Annab ADR-i mustandi | Claude | kopeeri ainult vajadusel |
| `claude/agents/backend.md` | Muudab serveripoolset koodi lead'i antud failides ja käivitab backend'i verify-käsu | Claude | kopeeri ainult vajadusel |
| `claude/agents/frontend.md` | Muudab kasutajaliidese koodi lead'i antud failides ja käivitab frontend'i verify-käsu | Claude | kopeeri ainult vajadusel |
| `claude/agents/optimizer.md` | Parandab jõudlust ainult mõõdetud baseline'i järgi | Claude | kopeeri ainult vajadusel |
| `claude/agents/security.md` | Kontrollib muudatust turvanurga alt. Ei muuda faile | Claude | kopeeri ainult vajadusel |
| `claude/agents/sql.md` | Kirjutab andmebaasi skeemi muudatused ja migratsioonid. Ei rakenda neid | Claude | kopeeri ainult vajadusel |
| `claude/agents/tester.md` | Kirjutab ja käivitab testid acceptance criteria järgi. Ei muuda production koodi | Claude | kopeeri ainult vajadusel |
| `github/agents/analyst.agent.md` | Muudab soovi nõueteks ja acceptance criteria'ks, kirjutab spec'i | Copilot | kopeeri ainult vajadusel |
| `github/agents/architect.agent.md` | Teeb otsused enne koodi: moodulid, liidesed, andmemudel. Annab ADR-i mustandi | Copilot | kopeeri ainult vajadusel |
| `github/agents/backend.agent.md` | Muudab serveripoolset koodi lead'i antud failides ja käivitab backend'i verify-käsu | Copilot | kopeeri ainult vajadusel |
| `github/agents/frontend.agent.md` | Muudab kasutajaliidese koodi lead'i antud failides ja käivitab frontend'i verify-käsu | Copilot | kopeeri ainult vajadusel |
| `github/agents/optimizer.agent.md` | Parandab jõudlust ainult mõõdetud baseline'i järgi | Copilot | kopeeri ainult vajadusel |
| `github/agents/security.agent.md` | Kontrollib muudatust turvanurga alt. Ei muuda faile | Copilot | kopeeri ainult vajadusel |
| `github/agents/sql.agent.md` | Kirjutab andmebaasi skeemi muudatused ja migratsioonid. Ei rakenda neid | Copilot | kopeeri ainult vajadusel |
| `github/agents/tester.agent.md` | Kirjutab ja käivitab testid acceptance criteria järgi. Ei muuda production koodi | Copilot | kopeeri ainult vajadusel |
| `docs/lead/LEAD.md` | Lead juhend, versioonitud | mõlemad | kopeeri |
| `docs/handover.md` | Järgmise arendaja käsiraamat | mõlemad | töö käigus muutub: kirjuta üle iga töö lõpus |
| `docs/plans/_template.md` | Plaani mall, koos omanike tabeliga | mõlemad | kopeeri mallina |
| `docs/tickets/_template.md` | Pileti tekstide mall (kokkuvõte, kirjeldus, AC, kommentaarid) | mõlemad | kopeeri mallina |
| `docs/tickets/_naide-pilet.md` | Näidispilet, uus funktsioon (sünteetiline) | ei kopeerita | ära kopeeri |
| `docs/tickets/_naide-bugi.md` | Näidispilet, bugi (sünteetiline) | ei kopeerita | ära kopeeri |
| `docs/plans/_naide-bugi-plaan.md` | Näidisplaan ja tulemus, bugi (sünteetiline) | ei kopeerita | ära kopeeri |
| `docs/plans/_naide-plaan.md` | Näidisplaan ja tulemus, spec-driven, ootab kinnitust (sünteetiline) | ei kopeerita | ära kopeeri |
| `docs/specs/_template.md` | Spec mall: eesmärk, nõuded ID-dega, piirangud, edu kriteerium | mõlemad | kopeeri mallina |
| `docs/decisions/_template.md` | ADR mall: kontekst, otsus, alternatiivid, tagajärjed | mõlemad | kopeeri mallina; iga otsus oma fail |
| `docs/specs/migratsioon-template.md` | Suure migratsiooni spec: faasid, AC, verify-käsud, omanikud, piirangud | mõlemad | kopeeri mallina |
| `docs/stack/_template.md` | Tehnoloogiapinn: keel, raamistik, versioonid, verify-käsud, keelatud valikud | mõlemad | kopeeri ja täida, nimeta `docs/stack.md` |
| `docs/specs/_naide-paeviku-otsing.md` | Kursuse illustratsioon (päevikuotsing) | ei kopeerita | ära kopeeri |
| `tasks/todo.md` | Praegune töö | mõlemad | töö käigus muutub: kirjuta üle iga töö alguses |
| `HISTORY.md` | Tehtud töö logi | mõlemad | töö käigus muutub: kopeeri päis, kirjed lisanduvad |
| `tools/check-owners.sh` | Kontrollib, et agent muutis ainult oma faile | mõlemad | kopeeri |
| `tools/lead-preflight.sh` | Enne lead'i: kontrollib eeldusfailid ja plaani agendifailid, teatab puudujäägid kohe | mõlemad | kopeeri |
| `workflows/verify-gate.yml` | Spec-kit workflow: typecheck ja testid shell-sammudena, ilma agendi sammudeta | spec-kit projekt | kopeeri ja asenda käsud |
| `README.md` (see fail) | Juhend mallide kohta | kursus | ära kopeeri |

Komplekt C (täielik) lisab rollid analyst, architect, backend, frontend, sql, tester, security ja optimizer. Kopeeri ainult need, mida vajad. Komplektide kirjeldus ja näited on kursuse lehel "Agentide komplektid ja näited".

Agendite mudelid on failis `model` väli. Väärtused: Claude `haiku`, `sonnet`, `opus`; Copilot vali `/model` abil. Need on algväärtused, mitte nõue.
