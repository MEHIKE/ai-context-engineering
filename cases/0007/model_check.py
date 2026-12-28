import sys, glob
table = {"lead": "haiku", "implementer": "haiku", "reviewer": "sonnet", "analyst": "sonnet"}
bad = 0
for f in sorted(glob.glob("agents/*.md")):
    name = f.split("/")[-1][:-3]
    if name not in table: continue
    model = [l for l in open(f, encoding="utf-8").read().splitlines() if l.startswith("model:")][0].split(":", 1)[1].strip()
    ok = model == table[name]
    print(("OK  " if ok else "FAIL"), f"{name}: model={model}, tabel={table[name]}")
    bad += (not ok)
sys.exit(1 if bad else 0)
