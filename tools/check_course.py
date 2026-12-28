import re, sys
from pathlib import Path
from html.parser import HTMLParser
ROOT = Path("/Users/rynno/teach/ai-context-engineering")
files = sorted(list((ROOT/"lessons").glob("*.html")) + list((ROOT/"reference").glob("*.html")))
ids = {}
class P(HTMLParser):
    def __init__(s, f):
        super().__init__(); s.f = f; s.links = []; s.quizzes = []; s.cur = None; s.buttons = []
    def handle_starttag(s, tag, a):
        d = dict(a)
        if "id" in d: ids.setdefault(s.f, set()).add(d["id"])
        if tag == "a" and "href" in d: s.links.append(("a", d["href"]))
        if tag == "link" and "href" in d: s.links.append(("link", d["href"]))
        if tag == "script" and "src" in d: s.links.append(("script", d["src"]))
        if tag == "div" and "quiz" in (d.get("class") or "").split():
            s.cur = {"correct": d.get("data-correct"), "answers": []}; s.quizzes.append(s.cur)
        if tag == "button" and "data-answer" in d and s.cur is not None:
            s.cur["answers"].append(d["data-answer"])
    def handle_endtag(s, tag): pass
problems = []
parsed = {}
for f in files:
    text = f.read_text(encoding="utf-8")
    p = P(f); p.feed(text); parsed[f] = (p, text)
    for kind, href in p.links:
        if href.startswith(("http://", "https://", "mailto:", "#")) and not href.startswith("#"):
            continue
        target, _, anchor = href.partition("#")
        tf = (f.parent / target).resolve() if target else f
        if not tf.exists():
            problems.append(f"{f.relative_to(ROOT)}: missing file {href}"); continue
        if anchor:
            ids.setdefault(tf, set())
            if tf not in parsed and tf.suffix == ".html":
                tp = P(tf); tp.feed(tf.read_text(encoding="utf-8")); parsed[tf] = (tp, None)
            if anchor not in ids.get(tf, set()):
                problems.append(f"{f.relative_to(ROOT)}: missing anchor #{anchor} in {tf.name}")
    if f.parent.name == "lessons":
        n = len(p.quizzes)
        if n != 3: problems.append(f"{f.name}: {n} quizzes, expected 3")
        for q in p.quizzes:
            if q["correct"] not in q["answers"]:
                problems.append(f"{f.name}: correct {q['correct']} not in answers {q['answers']}")
# every page needs the sticky nav script (assets/nav.js)
for f in files + [ROOT/"index.html"]:
    if f not in parsed:
        pp = P(f); pp.feed(f.read_text(encoding="utf-8")); parsed[f] = (pp, None)
    srcs = [h for k, h in parsed[f][0].links if k == "script"]
    if not any(s.endswith("nav.js") for s in srcs):
        problems.append(f"{f.relative_to(ROOT)}: missing assets/nav.js (sticky riba)")
# 'Edasi lugemiseks' must not repeat the previous lesson (navigation is in the next-step block)
for f in files:
    if f.parent.name != "lessons": continue
    raw = f.read_text(encoding="utf-8")
    m = re.search(r'Edasi lugemiseks</h2>(.*?)(?=<div class="next-step"|<script|</body>)', raw, re.S)
    if not m: continue
    n = int(f.name[:4])
    for href in re.findall(r'href="([^"]+)"', m.group(1)):
        name = href.split("/")[-1]
        if re.match(r"\d{4}-", name) and int(name[:4]) == n - 1:
            problems.append(f"{f.name}: 'Edasi lugemiseks' linkib eelmist õppetundi ({name})")
letters = {}
for f in files:
    if f.parent.name == "lessons":
        for q in parsed[f][0].quizzes: letters[q["correct"]] = letters.get(q["correct"], 0) + 1
long_dash = re.compile("[\u2013\u2014]")
for f in files + [ROOT/"RESOURCES.md", ROOT/"NOTES.md", ROOT/"MISSION.md"]:
    t = f.read_text(encoding="utf-8")
    for i, line in enumerate(t.split("\n"), 1):
        if long_dash.search(line): problems.append(f"{f.relative_to(ROOT)}:{i}: long dash")
# every lesson and reference carries a version line: "Viimati uuendatud: DATE, versioon N."
for f in files:
    if not re.search(r"Viimati uuendatud: \d{4}-\d{2}-\d{2}, versioon \d+", f.read_text(encoding="utf-8")):
        problems.append(f"{f.relative_to(ROOT)}: puudub versioonirida")
# every template file (md, yml, sh) has a view page in vaade/ (tools/md_vaade.py)
for t in sorted((ROOT/"templates").rglob("*")):
    if t.is_file() and t.suffix in (".md", ".yml", ".sh"):
        if not (ROOT/"vaade"/t.relative_to(ROOT).with_suffix(".html")).exists():
            problems.append(f"{t.relative_to(ROOT)}: puudub vaate leht (tools/md_vaade.py)")
# quiz answer buttons carry no links: a link inside <button> is invalid HTML and a click on it answers the quiz
for f in files:
    if f.parent.name != "lessons": continue
    for b in re.findall(r'<button data-answer="[ABCD]">(.*?)</button>', f.read_text(encoding="utf-8"), re.S):
        if "<a " in b: problems.append(f"{f.name}: link kviisi vastusenupus")
print("files:", len(files), "| lessons:", sum(1 for f in files if f.parent.name=="lessons"))
print("correct-letter counts:", dict(sorted(letters.items())))
print("PROBLEMS:", len(problems))
for x in problems: print(" -", x)
