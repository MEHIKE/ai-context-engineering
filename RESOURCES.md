# AI Context Engineering Resources

Kontrollitud 2026-12-23, kui pole öeldud teisiti. Märgitud on, kas allikas on loetud täies ulatuses, osaliselt või ainult otsingukokkuvõttest.

## Knowledge

### AI ettevõtete juhised: Anthropic / Claude

- [Claude Code: best practices](https://code.claude.com/docs/en/best-practices). Ametlik. Loetud täies ulatuses 2026-12-23 (kaks osa). Plaanirežiimi lehel ei ole. Spec-intervjuu, fresh session, verifitseerimine (/verify, /code-review, Stop hook, /goal), CLAUDE.md sisu, /clear, /compact, Esc ja /rewind, subagendid.
- [Claude Code: memory](https://code.claude.com/docs/en/memory). Ametlik. Loetud täies ulatuses 2026-12-23 (kaks osa: 0-40 000 ja 40 000-lõpp). CLAUDE.md asukohad ja järjekord, @-import kuni 4 hop, alla 200 rea soovitus. Auto memory: `~/.claude/projects/<projekt>/memory/`, MEMORY.md esimesed 200 rida või 25 KB. AGENTS.md loetakse ainult siis, kui CLAUDE.md puudub. `.claude/rules` paths-filter. `/context all` ja `/memory`.
- [Claude Code: sub-agents](https://code.claude.com/docs/en/sub-agents). Ametlik. Loetud 2026-12-23 kolmes osas (0-40 000, 39 945-79 890 ja 79 890-lõpp; mudel, tööriistad, sügavus ja fork verbatim). Vaikimisi kuni kolm kihti peasessioonist; `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`. Mudeli järjekord: kutse parameeter, agendi fail (`model`), `CLAUDE_CODE_SUBAGENT_MODEL`, peasessiooni mudel. `tools` ei piira Bashi kaudu faili muutmist; käskude keeld `permissions.deny`. Efort ja foreground-detailid on kokkuvõttena.
- [Claude Code: agent teams](https://code.claude.com/docs/en/agent-teams). Ametlik. Loetud täies ulatuses 2026-12-23. Katsetuslik (CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1). Ei ole nested, üks tiim sessiooni kohta, soovitus 3 kuni 5 teammate'i, faili omanik.
- [Claude Code: permissions](https://code.claude.com/docs/en/permissions). Ametlik. Režiimid, deny-ask-allow järjekord, laiad reeglid. Osaliselt (40 000 / 99 000).
- [Claude Code: settings](https://code.claude.com/docs/en/settings). Ametlik. Neli seadete faili, järjekord managed, käsurea, local, project, user. Loetud.
- [Claude Platform: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows). Ametlik. Context rot, compaction. Loetud.
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents). 2025-09-29. Loetud parafraasina. Enne tsiteerimist lugeda originaal.

- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). 2025-11-26, Justin Young. Loetud 2026-12-23. Initializer, progressifail, feature-nimekiri `passes`-väljaga, üks feature korraga, sessiooni algusrutiin. Lessonis 0014.

- [Claude Code: skills](https://code.claude.com/docs/en/skills). Ametlik. Loetud täies ulatuses 2026-12-23 (kolm osa). Asukohad `.claude/skills/<nimi>/SKILL.md` ja `~/.claude/skills/`. Kõik väljad valikulised, `description` soovitatud. `SKILL.md` alla 500 rea. `context: fork` ja `skills` väli eristavad skilli ja alamagenti.

### Harness ja kontroll (2026-12-27)

- [Birgitta Böckeler, "Harness engineering for coding agent users"](https://martinfowler.com/articles/harness-engineering.html), martinfowler.com, 2026-04-02. Loetud täies ulatuses 2026-12-27. Tsitaadid lühendatud, allika piirang. Guides (feedforward) ja sensors (feedback), computational ja inferential kontroll. Glossary: guide, sensor, computational ja inferential.
- [Claude Code: hooks](https://code.claude.com/docs/en/hooks). Ametlik. Loetud osaliselt 2026-12-27 alamagendi kaudu. PreToolUse osa sõnasõnaliselt: exit 2 blokeerib, stderr läheb Claude'ile. Stop-hooki osa ainult kokkuvõttes, ei ole kasutatud. Lehel ei ole kuupäeva. Õppetund 0009.
- Lucas Fernandes, "I Stopped Writing Prompts and Built an Agent Harness for Spring Boot", Medium, 2026-10-16. Loetud pasted tekstina 2026-12-27, URL puudub. Praktiline näide: Nerviz repo ja artikli väited kontrollimata. Spec külmutamine guard-hookiga, õppetund 0025.

### GitHub Copilot: ametlik

- [Copilot custom instructions (concepts)](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions). Loetud uuesti 2026-12-23. Juhendi tüübid. CLI kombineerib juhendid ilma üldise järjekorrata. GitHub.com Chat järjekord on eraldi. Lühikesed, eneseseisvad lauseid.
- [Copilot custom instructions support](https://docs.github.com/en/copilot/reference/custom-instructions-support). Loetud täies ulatuses 2026-12-23. CLI loeb `.github/copilot-instructions.md`, `.github/instructions/**`, `AGENTS.md`, `CLAUDE.md` ja `GEMINI.md`. GitHub.com Copilot Chat loeb ainult `copilot-instructions.md`-i. `.claude/rules` ei ole tabelis. Suurusepiiri ei ole kirjas.
- [Add repository custom instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions). Loetud. Failitüübid, `applyTo`.
- [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration). Loetud. Frontmatteri võtmed, tööriistade aliasid, 30 000 tähemärki.
- [Creating custom agents for CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli). Loetud. Asukohad, kutsumine.
- [Choose a model (CLI)](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/choose-a-model). Loetud. /model, /config model, Fusion.
- [Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models). Lehel ei ole kuupäeva. Osaliselt (387 000 tähemärki). Mudelinimed on snapshot.
- [Best practices for Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-best-practices). Loetud. Instructions, tööriistad, plaanirežiim (plan.md), voog, /clear ja /new, /context, /review, /delegate, /permissions.
- [Copilot CLI application card (responsible use)](https://docs.github.com/en/copilot/responsible-use/copilot-cli). Osaliselt (39 925 tähemärki verbatim, ülejäänu kokkuvõttest). Failipääs, load, assisted, hoiatused.
- Copilot CLI `--help` (kohalik). Lipud `--allow-tool`, `--deny-tool`, `--allow-all-tools`, `-p`, `--model`, `--agent`. Loetud.

- [Copilot CLI allowing tools](https://docs.github.com/en/copilot/how-tos/copilot-cli/allowing-tools). Loetud 2026-12-23. Deny võidab allow-d, sh `--allow-all` ja salvestatud load. Käsurea load on ainult sessioonis. Salvestatud load: `~/.copilot/permissions-config.json`. `allowedUrls` on `settings.json`-is. `/reset-allowed-tools` tühistab sessiooni load ja viib režiimi manuaalseks.
- [Copilot CLI /fleet](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/fleet) ja [speed-up task completion](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion). Loetud 2026-12-23 (lühikesed, 4 074 ja 4 634 tähemärki). Peamine agent lagundab töö, subagendid töötavad paralleelselt, kui see on võimalik. Blogi (https://blog.github.com/ai-and-ml/github-copilot/run-multiple-agents-at-once-with-fleet-in-copilot-cli/; 2026-04-01, uuendatud 2026-04-14; loetud 2026-12-23, redirect 301 kaudu): orkestraator lagundab töö ja sõltuvused; sõltuvus deklareeritakse promptis (näiteks "(depends on 1)"); subagendid jagavad failisüsteemi, lukustust ei ole, viimane kirjutab üle; vaikemudel on praegune vaikemudel, mudel võib olla custom agendi failis. Kulu: "more GitHub AI Credits"; blogi: "Fleet adds coordination overhead". Custom agendi valib kas kasutaja (`@nimi`) või Copilot kirjelduse järgi.

- [Managing context in Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management). Loetud täies ulatuses 2026-12-23 (HTTP 200, kuupäev lehel puudub). 80% taustakokkuvõte, 95% ootamine, /compact, /context. Lävi sõltub kliendist. Kokkuvõte kaotab detaile.
- [Configure Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/configure-copilot-cli). Loetud täies ulatuses 2026-12-23 (HTTP 200, kuupäev puudub). Path permissions: vaikimisi cwd, alamkataloogid, temp. `--allow-all-paths`, `--disallow-temp-dir`, trusted folders on eraldi sandboxist. `--add-dir` lehel ei ole.

- [Copilot custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration). Loetud täies ulatuses 2026-12-23. `description` kohustuslik; `name`, `tools`, `model`, `target`, `disable-model-invocation`, `user-invocable`, `mcp-servers`, `metadata` valikulised. Tööriistade aliased: execute, read, edit, search, agent, web, todo. Keha kuni 30 000 tähemärki. Mudeli väärtuste nimekiri puudub.
- [Copilot CLI: create custom agents](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli). Loetud täies ulatuses 2026-12-23. Asukoht `.github/agents/` (projekt) ja `~/.copilot/agents/` (isiklik). Laiend `.agent.md` või `.md`. Kutse: `/agent`, `copilot --agent <id>`, nimetamine promptis. Mudel failis (`model`).
- [Copilot CLI: create skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-skills). Loetud täies ulatuses 2026-12-23. Projekt: `.github/skills/`, `.claude/skills/`, `.agents/skills/`. Isiklik: `~/.copilot/skills/`, `~/.agents/skills/`. Fail `SKILL.md`; `name` ja `description` kohustuslik; `license` ja `allowed-tools` valikulised. Kaustas võivad olla skriptid. Copilot valib skilli kirjelduse järgi; `/skill-nimi` promptis.

### GitHub Copilot: blogid ja juhised

- [GitHub blog: How to write a great agents.md](https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/). Matt Nigh, 2025-11-19. Loetud. Kuus ala (commands, testing, structure, style, git, boundaries). Meetod ei ole kirjeldatud: valik ja hindamine puuduvad.

### Avatud standard: AGENTS.md

- [agents.md](https://agents.md). Loetud. Tavaline Markdown, ei ole nõutud välju, lähim fail võidab. Haldab Agentic AI Foundation (Linux Foundation). Loetud. "over 60k" arv on lehe enda väide, kontrollimata.
- [AAIF: writing an effective AGENTS.md](https://aaif.io/blog/writing-an-effective-agents-md). 2026-08-13. Loetud. Viitab Gloaguen et al. ja Lulla et al.
- [AAIF: measuring AGENTS.md, five runs](https://aaif.io/blog/measuring-agents-md-what-five-runs-show-that-one-doesn-t). 2026-07-22. Loetud. Ühe repo ja ühe agendi katse, viis jooksu kumbki tingimus. Ambiguous ülesanne: mediaan −27% kell, −24% kulu.

### OWASP: turvalisus

- [OWASP LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/). Loetud. "no reliable prevention mechanism exists today". 11 leevendust, Rule of Two.
- [OWASP LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/). Loetud. Juurpõhjused, ennetus, kahju piiramine.
- [OWASP LLM Top 10 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/). Loetud, kümme riski. Lehe footer ütleb 2025 copyright, nimekiri on 2026.
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/). Nimekiri loetud 2026-12-23: ASI01 kuni ASI10. ASI02 detailleht loetud: https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/. ASI02 viitab LLM06:2025, LLM nimekiri paneb selle LLM03:2026.
- Agentic Top 10 2026 (ASI kodid). Nimetatud viidetes, **lugemata**.

## Mõõtmine

- [arXiv 2302.06590: The Impact of AI on Developer Productivity: Evidence from GitHub Copilot](https://arxiv.org/abs/2302.06590). Peng, Kalliamvakou, Cihon, Demirer. HTML v1 loetud. PDF ei olnud loetav. Kontroll: 95 värvatud, 35 lõpetas.
- [METR, 2025-07-10](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/). Loetud. 16 arendajat, 246 issue'd, 19% aeglasem AI-ga. Banner: aegunud.
- [METR, 2026-02-24: We are Changing our Developer Productivity Experiment Design](https://metr.org/blog/2026-02-24-uplift-update/). Loetud. 57 arendajat, 143 repot, 800+ ülesannet. Autorid: "unreliable signal". Märgi tähendus defineerimata.
- [dora.dev: DORA's software delivery performance metrics](https://dora.dev/guides/dora-metrics-four-keys/). Uuendatud 2026-01-05. Loetud. Viis mõõdikut, ilma valemiteta.
- DORA ajalugu, [dora.dev/insights/dora-metrics-history](https://dora.dev/insights/dora-metrics-history). Loetud 2026-12-23. 2014 neli muutujat, 2023 MTTR nimetati ümber, 2024 viies mõõdik (deployment rework rate). Scope (meeskond, rakendus, organisatsioon) ei ole kirjas.

## Sünkroonimine ja ühtlus (oma)

- Kursuse mallid: `templates/claude/agents/`, `templates/github/agents/`. Parandatud: `WebSearch` ja `WebFetch` → `web`.

## Wisdom (Communities)

- Kinnitatud kogukonda ei ole. Vt Gaps.

## Spec-driven arendus (2026-12-23)

- [Fowler ja Böckeler, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl"](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) (15.10.2025). Loetud täies ulatuses 2026-12-23 ja 2026-12-24. Definitsioon, kolm taset, kolm tööriista (katsed 09.2025), kriitika ja lahtised küsimused. Ei sisalda võrdlustabelit ega soovitust. Tööriistade staatus võib olla muutunud.
- [Thoughtworks, Liu Shangqi, "Spec-driven development: Unpacking one of 2025's key new AI-assisted engineering practices"](https://www.thoughtworks.com/en-ca/insights/blog/agile-engineering-practices/spec-driven-development-unpacking-2025-new-engineering-practices) (04.12.2025). Loetud täies ulatuses 2026-12-23. Eelised ja puudused loetletud, ei ole mõõdetud. "Emerging practice".
- [Piskala, arXiv:2602.00180](https://arxiv.org/html/2602.00180v1) (30.01.2026). Loetud täies ulatuses 2026-12-23 (kaks osa). Kolm taset, golden rule, review gates. Oma katseid ei ole; juhtumid mõõtmata; autorid ütlevad, et SDD ei ole universaalne.
- [Osmani, "How to write a good spec for AI agents"](https://addyosmani.com/blog/good-spec/) (13.01.2026). Loetud täies ulatuses 2026-12-23 (kaks osa). Printsiibid, spec näidis, elav dokument, pikkus ja kontekst. Autori taust (Anthropic, Claude Code) on lehe enda väide.
- [GitHub spec-kit](https://github.com/github/spec-kit) README ja [spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md). Loetud 2026-12-23. MIT. Paigaldus `uv tool install specify-cli`, `specify init <kaust> --integration <võti>`. Käsud: constitution, specify, clarify, plan, checklist, tasks, analyze, implement, converge. Kuju `/speckit-*` (README) või `/speckit.*` (spec-driven.md). Viimase release'i kuupäev ei ole nähtav.
- [spec-kit quickstart](https://github.github.io/spec-kit/quickstart.html). Loetud täies ulatuses 2026-12-23. Taskify näide ja promptid. spec.md sisu ei ole näidatud.
- [spec-kit integrations](https://github.github.io/spec-kit/integrations/index.html) ja [artifacts](https://github.github.io/spec-kit/overview/artifacts.html). Loetud 2026-12-23. 41 integratsiooni. Genereeritud komandeid ja skille ei muudeta käsitsi; kohandused presets ja overrides kaudu; uuendamine `specify integration upgrade` kaudu, muudetud genereeritud fail peatab uuenduse (proovitud 2026-12-23, vt 0024).
- [Kiro dokumentatsioon](https://kiro.dev/docs/specs/) (lehed uuendatud 2026). Loetud 2026-12-23: Specs, Feature Specs, Requirements-First, Tech Design-First, Best Practices. Kolm faili (requirements.md, design.md, tasks.md), EARS-vorm, töövoo valik loomisel. Vendori dokumentatsioon.
- [spec-kit installation](https://github.github.io/spec-kit/installation.html), [integrations/cli](https://github.github.io/spec-kit/integrations/cli.html), [upgrade](https://github.github.io/spec-kit/upgrade.html), [existing-projects](https://github.github.io/spec-kit/how-to/existing-projects.html), [customization](https://github.github.io/spec-kit/how-to/customization.html), [evolving-specs](https://github.github.io/spec-kit/how-to/evolving-specs.html), [cheat-sheet](https://github.github.io/spec-kit/cheat-sheet.html). Loetud 2026-12-23 (lühilõigud verbatim). Paigaldus: uv, pipx, PyPI; Python 3.11+. Uuendus: `specify self upgrade` (CLI), `specify integration upgrade` (projektifailid), `--force` ülekirjutab. Existing-projects: baseline ja `--force` hoiatus; constitution "Do not invent standards merely to fill the constitution template". Evolving-specs: kavatsuse muutus, analyze ei muuda, converge on append-only. Lugemata: persisting-specs, extensions/cli, presets/cli, install/uv, pipx, air-gapped.
- [spec-kit CHANGELOG](https://raw.githubusercontent.com/github/spec-kit/refs/heads/main/CHANGELOG.md) (raw; GitHubi lehe sisu ei tulnud kätte). Loetud 2026-12-23, 167 941 tähemärki. Viimane kirje 1.5.1 (2026-12-15). 1.5.0: PowerShell 5.1 tugi aegub. Breaking-märgised: 1.3.0 (taskstoissues eemaldatud), 0.10.0 (`--ai` lipud eemaldatud).
- [spec-kit presets/api](https://github.github.io/spec-kit/presets/api.html), [presets/overview](https://github.github.io/spec-kit/presets/overview.html), [extensions/overview](https://github.github.io/spec-kit/extensions/overview.html). Loetud 2026-12-23. Lahendamise järjekord: project-local override, presets, extensions, core. Extensions-lehe näited on vanad (footer 2026-01-28, versioon 0.1.0).
- [spec-kit integrations/copilot](https://github.github.io/spec-kit/integrations/copilot.html) ja [claude](https://github.github.io/spec-kit/integrations/claude.html). Loetud 2026-12-23 (agendi raport). Copilot skills-režiim: `.github/skills/speckit-*/SKILL.md`; commands-režiim: `.github/agents/`, `.github/prompts/`. Claude: `.claude/skills/speckit-*/SKILL.md`. Proovitud ainult Copilot skills-režiim.
- Kohalikud kontrollid 2026-12-23: `specify` 1.5.1 (`workflow --help`, `info`, `resolve`, `artifact info`) ja GitHub Copilot CLI 1.0.129 (`--help`: `-p`, `--allow-all-tools`, `--no-ask-user`, `--max-ai-credits`, miinimum 30). Need on kasutatud õppetundides 0021 ja 0025. Dokumentatsioon ei ole, see on CLI abi.

- [Spring Boot 4.1 system requirements](https://docs.spring.io/spring-boot/4.1/system-requirements.html). Loetud 2026-12-23. Spring Boot 4.1.3: Java 17+, ühilduv kuni Java 27, Spring Framework 7.0.11+, Maven 3.6.3+, Gradle 8.14+. Kasutatud 0022 ja 0026.
- [Spring Boot 4.2.0 blog](https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now/). Loetud 2026-12-23. Välja antud 19.11.2026. 4.2 nõuete leht (`/4.2/system-requirements.html`) annab 302 ja ei ole loetud.
- [JDK 25 GA (OpenJDK)](https://mail.openjdk.org/pipermail/jdk-dev/2025-September/010483.html) ja [Oracle Java 25 press](https://www.oracle.com/ae-ar/news/announcement/oracle-releases-java-25-2025-09-16/). Otsingutulemus 2026-12-23. GA 16.09.2025; Oracle toetus kuni 09.2028, hiljem kuni 09.2033. openjdk.org leht andis 403.

- [GitHub blog, Den Delimarsky, "Spec-driven development with AI: Get started with a new open source toolkit"](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/) (02.09.2025). Loetud 2026-12-24. Spec Kit on "toolkit" ja "our experiment", mitte standard. Töötab Copilot, Claude Code ja Gemini CLI-ga. Neli faasi: specify, plan, tasks, implement. "Crucially, your role isn't just to steer. It's to verify."

## Tööriistade uuendused (2026-12-24)
- [GitHubi blogi, "What's new with GitHub Copilot coding agent"](https://github.blog/ai-and-ml/github-copilot/whats-new-with-github-copilot-coding-agent/) (26.02.2026). Loetud 2026-12-24. Mudelivalik, enesekontroll, turvaskaneerimine, kohandatud agendid, CLI-üleandmine.
- [GitHubi changelog, Copilot CLI agent JetBrains IDE-des](https://github.blog/changelog/2026-05-13-introducing-copilot-cli-agent-and-unified-sessions-view-in-github-copilot-for-jetbrains-ides/) (13.05.2026). Loetud 2026-12-24. Public preview.
- [GitHubi changelog, "GitHub Copilot weekly releases: August 10"](https://github.blog/changelog/2026-08-13-github-copilot-weekly-releases-august-10) (13.08.2026). Loetud 2026-12-24. Agent Plugins 1.0 GA.
- [Claude Code "What's new", nädal 16](https://code.claude.com/docs/en/whats-new/2026-w16.md), [nädal 20](https://code.claude.com/docs/en/whats-new/2026-w20.md), [nädal 30](https://code.claude.com/docs/en/whats-new/2026-w30.md). Loetud 2026-12-24. Routines, /goal, /code-review taustaagendina.
- [Claude Code changelog](https://code.claude.com/docs/en/changelog). Ei loetud täielikult; kasutatud ainult viitena.

## Java moderniseerimine (2026-12-29)

- [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441). Ametlik JEP. Otsingu kokkuvõte 2026-12-29, lehte ei avatud täies ulatuses. Staatus: Closed/Delivered, release 21. Switch töötab mis tahes tüüpi väärtusel, case-sildid võivad olla mustrid, guard on `when`. Dominance ja exhaustiveness reeglid jäid kontrollimata.
- [JEP 440: Record Patterns](https://openjdk.org/jeps/440). Ametlik JEP. Otsingu kokkuvõte 2026-12-29. Release 21, eelvaated JEP 405 (19) ja JEP 432 (20). Lagundab record-i komponentideks, mustrid võivad olla pesastatud.
- [JEP 431: Sequenced Collections](https://openjdk.org/jeps/431). Ametlik JEP. Otsingu kokkuvõte 2026-12-29. Release 21. `getFirst()`, `getLast()` ja `reversed()` on `SequencedCollection`-is. `reversed()` tagastab vaate. `List` ja `Deque` kattuvad covariant `reversed()` tõttu võivad vanad klassid Java 21-le üleminekul kompileerimise vea anda (Baeldung, otsing).
- [Oracle: Java Language Changes Summary, Java 21](https://docs.oracle.com/en/java/javase/21/language/java-language-changes-summary.html). Ametlik. Otsingu kokkuvõte 2026-12-29. Records (JEP 395) ja record patterns ning pattern switch on Java 21 tabelis püsivad funktsioonid.
- [Oracle: Java 16 teadaanne](https://www.oracle.com/news/announcement/oracle-announces-java-16-031621.html) (märts 2021). Ametlik. Otsing 2026-12-29. Pattern matching `instanceof` (JEP 394) ja records (JEP 395) finaliseeritud Java 16-s.
- [Oracle: Java Language Changes Summary, Java 17](https://docs.oracle.com/en/java/javase/17/language/java-language-changes-summary.html). Ametlik. Otsing 2026-12-29. Text blocks (JEP 378) on tabelis püsiv. Java 15 kui finaliseerimise versioon on hinnang, mitte kinnitatud.
- [Oracle: Significant Changes in JDK 25](https://docs.oracle.com/en/java/javase/25/migrate/significant-changes-jdk-25.html) ja [InfoQ: Java 25 released](https://www.infoq.com/news/2025/09/java25-released) (september 2025). Ametlik ja uudis. Otsing 2026-12-29. Java 25 on LTS, järgmine LTS pärast 21. Keeles: JEP 511 (module import), JEP 512 (compact source files), JEP 513 (flexible constructor bodies). JEP 507 (primitive patterns) on preview. Allikad lahknevad JEP 511 staatuses, usaldusväärsem on Oracle.
- [OpenRewrite: Migrate to Java 21](https://docs.openrewrite.org/running-recipes/popular-recipe-guides/migrate-to-java-21). Tööriist. Otsing 2026-12-29. Recipe `UpgradeToJava21` (moodul `rewrite-migrate-java`), käivitus `mvn rewrite:run`, enne dry run. Teeb text blocks, `getFirst()`/`getLast()` ja pattern switchi. Juhend kasutab versiooni 3.59.0, GitHubi releases lehel on ülal 2.29.0. Enne kinnitamist kontrolli Maven Centralist.
- [OpenRewrite: NoGuavaJava21](https://docs.openrewrite.org/recipes/java/migrate/guava/noguavajava21). Tööriist. Otsing 2026-12-29. Eelistab JDK standardklasse Guava asemel, rakendub ainult Java 21+ projektis.
- [SonarSource RSPEC-6880](https://rules.sonarsource.com/java/tag/java21/RSPEC-6880) (if-else ahel -> switch), [RSPEC-6878](https://rules.sonarsource.com/java/tag/java21/RSPEC-6878) (record patterns), [RSPEC-6201](https://rules.sonarsource.com/java/tag/java16/RSPEC-6201) (instanceof + cast). Reeglite leht. Otsing 2026-12-29, lehti ei avatud. Väljaanne ja staatus kontrollimata. Kombineeritud reeglit (if-else + record deconstruction) ei leitud.
- [PMD: errorprone reeglid](https://docs.pmd-code.org/latest/pmd_rules_java_errorprone.html). Otsing 2026-12-29. Modernisatsiooni reegleid ei leitud, reeglid on defektidele. Optional.get() -> orElseThrow() ettepanek on PMD GitHubi issue'na, staatus kontrollimata.
- [Picnic Error Prone Refaster, OptionalRules](https://docs.openrewrite.org/recipes/picnic/errorprone/refasterrules/optionalrulesrecipes). Otsing 2026-12-29. Refaster mall eelistab `Optional#orElseThrow()` kui `get()`.
- Kasutaja kleebitud Medium-artikkel "Stop Writing One-Line Strategy Classes: 4 Java 21 Patterns Senior Developers Use Instead" (autor HabibWahid). URL kleebitud ei olnud, kuupäev teadmata (kleebitud 2026-12-29). Kontrollitud javac 21 ja 17 peal (2026-12-29): `default` lõks, guard-järjekord, `null` NPE, pattern switch `--release 17` peal ei kompileeru. Kontrollimata: Strategy vs sealed otsus, Result-tüüp, Jackson, shared jar `MatchException`.

## Java 21 vs 25: erinevused ja kasutus (2026-12-29)

- [Oracle: Significant Changes in JDK 25](https://docs.oracle.com/en/java/javase/25/migrate/significant-changes-jdk-25.html), koos lingitud lehtedega removed-apis, removed-tools-and-components ja security-updates. Ametlik. Loetud web-fetch agendiga 2026-12-29. Sisu: eemaldatud API-d JDK 22 kuni 25, for removal, käitumise muutused. JEP 511 staatus lahkneb: keele kokkuvõte ütleb püsiv, migratsioonileht preview. Kompilaator näitas, et 25-s kompileerub ilma liputa.
- [Oracle: Java Language Changes Summary, JDK 25](https://docs.oracle.com/en/java/javase/25/language/java-language-changes-summary.html). Ametlik. Loetud web-fetch agendiga 2026-12-29.
- [JEP 513: Flexible Constructor Bodies](https://openjdk.org/jeps/513). Ametlik JEP. Otsing 2026-12-29. Release 25. Eelvaated JEP 447 (22), 482 (23) ja 492 (24).
- [Azul: Java 25 kokkuvõte](https://www.azul.com/?p=92071). Otsing 2026-12-29, lehte ei avatud. Scoped Values valmis 25-s (JEP 506). Virtuaallõimede `synchronized` pinning eemaldati 24-s, mitte 25-s. Compact object headers (JEP 519). Stable Values, Structured Concurrency ja primitive patterns on preview.
- [JRebel: 2026 Java Developer Productivity Report](https://www.jrebel.com/resources/java-developer-productivity-report-2026/java-languages-technologies). Arendajate küsitlus, otsing 2026-12-29. Java 21 48%, Java 17 48%, Java 25 16% (eelmisel aastal 0). Mõõdab arendajate raporteeritud kasutust, mitte tootmist.
- [Datadog: State of Java](https://www.datadoghq.com/state-of-java/) ja [InfoQ: Datadog Java report 2026](https://infoq.com/news/2026/12/datadog-java-report-2026). Tootmistelemeetria, otsing 2026-12-29. Datadogi kliendid, valim on kallutatud. Java 21 40% teenustest, Java 25 9% (alates 09.2025). Umbes 90% Java 25 teenustest on ajakohased või ühe patchi taga.
- [Eclipse: Jakarta EE Developer Survey 2025](https://newsroom.eclipse.org/node/42867). Otsing 2026-12-29. Java 21 kasutus 43% (2024: 30%).
- Kompilaatori kontroll 2026-12-29 (javac 25.0.3 ja javac 21.0.7 JBR): `_` (21 preview, 25 final), flexible constructor bodies (21 viga, 25 final, käivitus 3), ScopedValue (21 preview, 25 final, käivitus `alice`, lapsilõim ei näe, ilma sidumata `NoSuchElementException`), Gatherers (21 puudub, 25 käivitus `[[1, 2], [3, 4], [5]]`), primitive patterns ja StableValue (25 preview, kompileerub ainult `--enable-preview`-ga), `import module` (21 viga, 25 final). Need on kompilaatori tulemused, mitte allikast.

## Gaps

- **Java 21 vs 25 (2026-12-29), lahtised**: Azul 2026 küsitluse versiooniprotsendid ei kinnitatud. JEP 485 (Gatherers final 24) ja JEP 491 (virtuaallõimed) ei avatud otse. JEP 447, 482 ja 492 vahepealsed staatused on raportist. Java 27 staatus ei kontrollitud. Structured Concurrency viies preview on raportist, ei kompileeritud.
- **Java moderniseerimine (2026-12-29), lahtised**: JEP 409, 361 ja 378 lehti ei avatud otse. `Stream.toList()`, `List.copyOf()` ja muud API-d ei ole allikast kinnitatud. Java 27 staatus kontrollimata. PMD ega Error Prone ei kata Java 21 moderniseerimist. Agendi ja skilli käitumine on proovitud Claude Code ja Copilot CLI-ga scratch-koopiates (`tasks/todo.md`, Partii 43, sammud 7 ja 10). Copilotis ei ole `tools: [read, search]` vastavust CLI lipule kinnitatud: `--available-tools` ei tunne neid nimesid, töötas `view glob grep skill`. Copilot mudel on mallis veel `TÄIDA`.
- **Spec-driven (2026-12-23), lahtised**: spec-kit persisting-specs, extensions/cli, presets/cli ja install/* (uv, pipx, air-gapped) lugemata. `specify self upgrade` ja konfliktiga `init --force` testimata; agendist käivitati ainult `/speckit-constitution` (17,58 krediiti). Ülejäänud käske ja workflow'd ei ole käivitatud; gate'ide käitumine on kontrollimata. Kiro CLI kohta ei ole kinnitust. Tessl praegune staatus kontrollimata. Thoughtworks Radar staatus ebaselge. Kõik võrdlused on sünteesitud allikatest, mitte mõõdetud.
- **Arendusvoo juhendid (2026-12-23), lahtised**: Claude sub-agents efort ja foreground-detailid on ainult kokkuvõttena. Copilot custom agent `model` väärtuste nimekiri puudub dokumentatsioonis. Copilot `/fleet` failide jagamine on blogist, mitte dokumentatsioonist. Copilot CLI kohta `.claude/rules` ei ole ametlikus tabelis (kohalik kontroll).

- **Copilot CLI context management**: lahendatud 2026-12-23. Uus URL `docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management` andis 200. 80% taustakokkuvõte ja 95% ootamine on lehel. Lävi ja käitumine sõltuvad kliendist. Vana URL `how-tos/copilot-cli/context-management` andis 404. `/clear` on kinnitatud CLI best practices lehel, mitte context management lehel.
- **Claude permissions lõpp** (60 000 tähemärki lugemata) ja **Claude memory lõpp**: @-impordi piir, circular import, managed settings asukoht OS-i kaupa.
- **Copilot supported models**: ajatu snapshot. Enne 0007 kasutamist kontrolli uuesti.
- **Tööriistade kohta**: `AskUserQuestion`-il ei ole Copilot vastet, seda ei ole kinnitatud ka lehel. `Agent` on kinnitatud alias `agent` (custom agents reference, loetud 2026-12-23).
- **METR 2026 andmekogu** (GitHub, lugemata).
- **Gloaguen et al. ja Lulla et al.**: arXiv abstraktid loetud 2026-12-23 (2602.11988, 2601.20404). Täistekstid ja ICLR 2026 versioon lugemata. Enne tsiteerimist loe PDF.
- **Senior-tasemel praktika meeskonna juhendite haldamises**: allikat ei ole. Ainult meie enda praktika.
- **Kogukond**: kinnitatud kõrge mõõdukusega kogukond puudub.

## Not yet read

- [Claude Platform: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices). Leitud otsingus.
- [Claude Platform: Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing). Leitud otsingus.
