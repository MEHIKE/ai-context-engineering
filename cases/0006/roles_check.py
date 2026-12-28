import sys, glob
expected = {"lint-check": {"Read", "Grep", "Glob", "Bash"}, "reviewer": {"Read", "Grep", "Glob"}, "implementer": {"Read", "Grep", "Glob", "Edit", "Write", "Bash"}}
bad = 0
for f in sorted(glob.glob("agents/*.md")):
    name = f.split("/")[-1][:-3]
    lines = open(f, encoding="utf-8").read().splitlines()
    tools = {t.strip() for t in [l for l in lines if l.startswith("tools:")][0].split(":", 1)[1].split(",")}
    ok = tools == expected[name]
    extra = tools - expected[name]
    print(("OK  " if ok else "FAIL"), name, sorted(tools), ("" if ok else f"liiga palju: {sorted(extra)}"))
    bad += (not ok)
sys.exit(1 if bad else 0)
