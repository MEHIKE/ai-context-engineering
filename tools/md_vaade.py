#!/usr/bin/env python3
"""Markdown-failide vaade: kujundatud HTML-leht ja tab toorsisuga.

Käivitus: .venv/bin/python tools/md_vaade.py   (vajab paketti markdown, vt tools/requirements.txt)
Väljund: vaade/ kaust, sama struktuur mis allikal. Genereeritud failid: ära muuda käsitsi,
käivita skript uuesti pärast md-muudatust. Brauser avab HTML-id ilma serverita (file://).
"""
import html
import posixpath
import re
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
VAADE = ROOT / "vaade"
ALLIKAS = ["templates/**/*.md", "MISSION.md", "RESOURCES.md", "CLAUDE.md", "HISTORY.md", "cases/**/*.md"]
# Mallide koodifailid (workflow ja skriptid): vaade näitab sisu koodiplokina, lingid viivad vaatele.
KOODIFAILID = ["templates/workflows/*.yml", "templates/tools/*.sh", "cases/**/*.py", "cases/**/*.sh", "cases/**/*.txt", "cases/**/*.json", "cases/**/*.java", "cases/**/*.ts", "cases/**/*.xml", "cases/**/.project", "cases/**/*.kts", "cases/**/*.gradle", "cases/**/*.properties", "cases/**/gradlew", "cases/**/gradlew.bat"]
KEEL = {".yml": "yaml", ".sh": "bash", ".py": "python", ".txt": "text", ".json": "json", ".java": "java", ".ts": "typescript", ".xml": "xml", ".project": "xml", ".kts": "kotlin", ".gradle": "groovy", ".properties": "properties", ".bat": "batch", "gradlew": "bash"}
EXTENSIONS = ["tables", "fenced_code"]

MALL = """<!DOCTYPE html>
<html lang="et">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{pealkiri}</title>
<link rel="stylesheet" href="{juur}assets/style.css">
<script src="{juur}assets/kujundus.js"></script>
</head>
<body>
<!-- Genereeritud tools/md_vaade.py abil. Ära muuda käsitsi. -->
<p class="allikas"><a href="{juur}index.html">Avaleht</a> · <a href="{kataloog}">Vaadatavad failid</a> · allikas: <code>{allikas}</code></p>
<div class="tabs" role="tablist">
  <button type="button" role="tab" aria-selected="true" data-tab="vaade">Vaade</button>
  <button type="button" role="tab" aria-selected="false" data-tab="toor">Toorsisu</button>
</div>
<main id="vaade">
{keha}
</main>
<pre id="toor" hidden>{toor}</pre>
<script>
document.querySelectorAll('[data-tab]').forEach(function (nupp) {
  nupp.addEventListener('click', function () {
    document.querySelectorAll('[data-tab]').forEach(function (n) {
      n.setAttribute('aria-selected', n === nupp ? 'true' : 'false');
    });
    document.getElementById('vaade').hidden = nupp.dataset.tab !== 'vaade';
    document.getElementById('toor').hidden = nupp.dataset.tab !== 'toor';
  });
});
</script>
<script src="{juur}assets/nav.js"></script>
</body>
</html>
"""


FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def frontmatter_koodiks(tekst: str) -> str:
    """YAML päis (--- ... ---) näidatakse koodiplokina, et read ei jookseks kokku."""
    m = FRONT.match(tekst)
    if not m:
        return tekst
    return "```yaml\n" + m.group(1) + "\n```\n" + tekst[m.end():]


def allikad() -> list[Path]:
    leitud = {}
    for muster in ALLIKAS + KOODIFAILID:
        for fail in sorted(ROOT.glob(muster)):
            if fail.is_file():
                leitud[fail] = True
    return list(leitud)


def sihtfail(allikas: Path) -> Path:
    return VAADE / allikas.relative_to(ROOT).with_suffix(".html")


def lingi_uus_sihtkoht(link: str, allikas: Path, sihtkoht: Path, md_sihid: dict) -> str:
    """Suunab md-allika lingi selle vaatele, muu suhtelise lingi jätab projekti juurest õigeks."""
    if re.match(r"^(https?:|mailto:|tel:|data:|#|/)", link):
        return link
    failitee, _, ankur = link.partition("#")
    ankur = f"#{ankur}" if ankur else ""
    algus = posixpath.join(allikas.relative_to(ROOT).parent.as_posix(), failitee)
    ruudus = Path(posixpath.normpath(algus))
    if ruudus.suffix == ".md" and ROOT / ruudus in md_sihid:
        sihtfail_ = md_sihid[ROOT / ruudus]
    else:
        sihtfail_ = ROOT / ruudus
    return posixpath.relpath(sihtfail_.as_posix(), sihtkoht.parent.as_posix()) + ankur


KOODI_MD = re.compile(r"<code>([^<]+?\.md)</code>")
ANKUR = re.compile(r"<a\b[^>]*>.*?</a>", re.S)


def md_alias(nimi: str):
    """Projektitee mallina: docs/stack.md on mall templates/docs/stack/_template.md; kohatäitjaga teed ja näidisnimed pileti, spec-i ja plaani malli."""
    n = html.unescape(nimi)
    if n == "docs/stack.md":
        return ROOT / "templates/docs/stack/_template.md"
    m = re.match(r"docs/([\w-]+)/", n)
    if m and ("<" in n or re.search(r"BUG-\d|NAIDE-\d|AAAA", n)):
        return ROOT / "templates" / "docs" / m.group(1) / "_template.md"
    return None


def md_sihtkoht(nimi: str, allikas: Path, md_sihid: dict):
    """Leiab nime järgi md-faili vaate: suhteliselt faili kaustast, mallide juurest või projekti juurest."""
    if nimi.startswith(("/", "http")):
        return None
    kandidaadid = [
        ROOT / posixpath.normpath(posixpath.join(allikas.relative_to(ROOT).parent.as_posix(), nimi)),
        ROOT / posixpath.normpath(nimi),
        ROOT / "templates" / posixpath.normpath(nimi),
    ]
    if allikas.relative_to(ROOT).parts[0] == "templates":
        # mallis viitab nimi malli kaustale (nt HISTORY.md -> templates/HISTORY.md), mitte kursuse juurfailile
        kandidaadid[1], kandidaadid[2] = kandidaadid[2], kandidaadid[1]
    if nimi.startswith(".github/"):
        kandidaadid.append(ROOT / "templates" / "github" / nimi[len(".github/"):])
    elif nimi.startswith(".claude/"):
        kandidaadid.append(ROOT / "templates" / "claude" / nimi[len(".claude/"):])
    for k in kandidaadid:
        if k in md_sihid:
            return md_sihid[k]
    a = md_alias(nimi)
    if a is not None and a in md_sihid:
        return md_sihid[a]
    return None


def koodi_lingid(keha: str, allikas: Path, sihtkoht: Path, md_sihid: dict) -> str:
    """Muudab <code>fail.md</code> lingiks, kui fail on vaates olemas."""
    anklid = [m.span() for m in ANKUR.finditer(keha)]

    def asenda(m):
        if any(a <= m.start() < b for a, b in anklid):
            return m.group(0)
        nimi = m.group(1)
        s = md_sihtkoht(nimi, allikas, md_sihid)
        if s is None:
            return m.group(0)
        href = posixpath.relpath(s.as_posix(), sihtkoht.parent.as_posix())
        return f'<a href="{href}"><code>{nimi}</code></a>'

    return KOODI_MD.sub(asenda, keha)


MD_TEKST = re.compile(r"(?<![\w/.&;-])([\w.&;/-]+\.md)(?![\w/-])")


def md_tekst_lingid(keha: str, allikas: Path, sihtkoht: Path, md_sihid: dict) -> str:
    """Tavatekstis ja <code>-s md-nimed lingiks, kui fail on vaates. Olemasolevad lingid ja koodiplokid jäävad puutumata."""
    osad = re.split(r"(<[^>]+>)", keha)
    anklis = False
    pre = False
    valjund = []
    for tok in osad:
        if tok.startswith("<"):
            madal = tok.lower()
            if madal.startswith("<a ") or madal == "<a>":
                anklis = True
            elif madal.startswith("</a"):
                anklis = False
            elif madal.startswith("<pre"):
                pre = True
            elif madal.startswith("</pre"):
                pre = False
            valjund.append(tok)
            continue
        if anklis or pre or not tok:
            valjund.append(tok)
            continue

        def asenda(m):
            nimi = m.group(1)
            s_ = md_sihtkoht(nimi, allikas, md_sihid)
            if s_ is None:
                return nimi
            href = posixpath.relpath(s_.as_posix(), sihtkoht.parent.as_posix())
            return f'<a href="{href}">{nimi}</a>'

        valjund.append(MD_TEKST.sub(asenda, tok))
    return "".join(valjund)


PRE = re.compile(r"<pre>.*?</pre>", re.S)
PRE_MD = re.compile(r"(?<![\w/.-])([\w.-]+(?:/[\w.-]+)*\.md)(?![\w/-])")


def pre_lingid(keha: str, allikas: Path, sihtkoht: Path, md_sihid: dict) -> str:
    """Sama koodiplokkide sees (nt YAML päis): md-nimed lingiks."""
    def plokk(m):
        def asenda(n):
            nimi = n.group(1)
            s = md_sihtkoht(nimi, allikas, md_sihid)
            if s is None:
                return nimi
            href = posixpath.relpath(s.as_posix(), sihtkoht.parent.as_posix())
            return f'<a href="{href}">{nimi}</a>'
        return PRE_MD.sub(asenda, m.group(0))

    return PRE.sub(plokk, keha)


HTML_NIMI = re.compile(r"(?<![\w/.-])([\w.-]+(?:/[\w.-]+)*\.html)(?![\w/-])")


def html_lingid(keha: str, allikas: Path, sihtkoht: Path) -> str:
    """Projektis olemasolevad HTML-lehed (nt reference/glossary.html) tekstis lingiks, ka juurest viidatult."""
    osad = re.split(r"(<[^>]+>)", keha)
    anklis = False
    valjund = []
    for tok in osad:
        if tok.startswith("<"):
            madal = tok.lower()
            if madal.startswith("<a ") or madal == "<a>":
                anklis = True
            elif madal.startswith("</a"):
                anklis = False
            valjund.append(tok)
            continue
        if anklis or not tok:
            valjund.append(tok)
            continue

        def asenda(m):
            nimi = m.group(1)
            if nimi.startswith(("/", "http")):
                return nimi
            kandidaadid = [
                ROOT / posixpath.normpath(posixpath.join(allikas.relative_to(ROOT).parent.as_posix(), nimi)),
                ROOT / posixpath.normpath(nimi),
            ]
            for k in kandidaadid:
                if k.is_file():
                    href = posixpath.relpath(k.as_posix(), sihtkoht.parent.as_posix())
                    return f'<a href="{href}">{nimi}</a>'
            return nimi

        valjund.append(HTML_NIMI.sub(asenda, tok))
    return "".join(valjund)


def pealkiri(keha: str, varu: str) -> str:
    leitud = re.search(r"<h1[^>]*>(.*?)</h1>", keha, re.S)
    if not leitud:
        return varu
    return html.unescape(re.sub(r"<[^>]+>", "", leitud.group(1))).strip()


def kataloog_leht(failid, md_sihid, pealkirjad):
    """Kõigi md-failide register: iga rida viib vaatele."""
    read = []
    for f in sorted(failid, key=lambda p: p.relative_to(ROOT).as_posix().lower()):
        rel = f.relative_to(ROOT).as_posix()
        href = posixpath.relpath(md_sihid[f].as_posix(), VAADE.as_posix())
        read.append(f'<tr><td><a href="{href}"><code>{html.escape(rel)}</code></a></td><td>{html.escape(pealkirjad[f])}</td></tr>')
    return (
        '<!DOCTYPE html>\n<html lang="et">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>Vaadatavad failid</title>\n'
        '<link rel="stylesheet" href="../assets/style.css">\n'
        '<script src="../assets/kujundus.js"></script>\n</head>\n<body>\n'
        '<!-- Genereeritud tools/md_vaade.py abil. Ära muuda käsitsi. -->\n'
        '<p class="allikas"><a href="../index.html">Avaleht</a></p>\n'
        '<h1>Vaadatavad failid</h1>\n'
        '<p class="lede">Kursuse mallid, skriptid ja dokumendid. Klõps avab vaate: kujundatud lehe ja tabi toorsisuga (koodifailidel ainult sisu).</p>\n'
        '<table>\n<tr><th>Fail</th><th>Pealkiri</th></tr>\n' + "\n".join(read) + '\n</table>\n'
        '<script src="../assets/nav.js"></script>\n</body>\n</html>\n'
    )


def main() -> int:
    failid = allikad()
    if not failid:
        print("VIGU: markdown-faile ei leitud:", ", ".join(ALLIKAS))
        return 1

    md_sihid = {f: sihtfail(f) for f in failid}
    pealkirjad = {}
    if VAADE.exists():
        shutil.rmtree(VAADE)

    for allikas in failid:
        sihtkoht = md_sihid[allikas]
        tekst = allikas.read_text(encoding="utf-8")
        if allikas.suffix == ".md":
            keha = markdown.markdown(frontmatter_koodiks(tekst), extensions=EXTENSIONS)
        else:
            rida = allikas.relative_to(ROOT).as_posix()
            keha = markdown.markdown(f"# {rida}\n\n```{KEEL[allikas.suffix or allikas.name]}\n{tekst}\n```\n", extensions=EXTENSIONS)
        keha = re.sub(
            r'(href|src)="([^"]*)"',
            lambda m: f'{m.group(1)}="{lingi_uus_sihtkoht(m.group(2), allikas, sihtkoht, md_sihid)}"',
            keha,
        )
        keha = koodi_lingid(keha, allikas, sihtkoht, md_sihid)
        keha = pre_lingid(keha, allikas, sihtkoht, md_sihid)
        keha = html_lingid(keha, allikas, sihtkoht)
        keha = md_tekst_lingid(keha, allikas, sihtkoht, md_sihid)
        juur = "../" * len(sihtkoht.relative_to(VAADE).parts)
        pealkirjad[allikas] = pealkiri(keha, allikas.stem)
        kohad = {
            "pealkiri": html.escape(pealkiri(keha, allikas.stem)),
            "kataloog": posixpath.relpath((VAADE / "index.html").as_posix(), sihtkoht.parent.as_posix()),
            "juur": juur,
            "allikas": html.escape(allikas.relative_to(ROOT).as_posix()),
            "keha": keha,
            "toor": html.escape(tekst),
        }
        leht = re.sub(r"\{(pealkiri|juur|allikas|keha|toor|kataloog)\}", lambda m: kohad[m.group(1)], MALL)
        sihtkoht.parent.mkdir(parents=True, exist_ok=True)
        sihtkoht.write_text(leht, encoding="utf-8")

    (VAADE / "index.html").write_text(kataloog_leht(failid, md_sihid, pealkirjad), encoding="utf-8")
    print(f"OK: {len(failid)} md-faili, vaade/ kaustas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
