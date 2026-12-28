import glob, os, re, sys
root = sys.argv[1]
feat = glob.glob(os.path.join(root, "specs", "001-*"))
if not feat:
    print("FAIL: kausta specs/001-*/ ei ole"); sys.exit(1)
d = feat[0]
probs = []
for f in ("spec.md", "plan.md", "tasks.md"):
    if not os.path.exists(os.path.join(d, f)):
        probs.append(f"{f} puudub")
if not probs and os.path.exists(os.path.join(d, "tasks.md")):
    tasks = [l for l in open(os.path.join(d, "tasks.md"), encoding="utf-8") if l.startswith("- [ ]")]
    no_v = [t.strip()[:40] for t in tasks if "verify:" not in t]
    if no_v: probs.append(f"{len(no_v)} ülesandel verify puudub")
if not probs and os.path.exists(os.path.join(d, "spec.md")):
    if "[küsi]" in open(os.path.join(d, "spec.md"), encoding="utf-8").read():
        probs.append("spec.md-s on lahtine [küsi]")
if probs:
    print("FAIL:", "; ".join(probs)); sys.exit(1)
print("OK:", d.split(root)[-1].lstrip("/"), "spec, plan, tasks olemas ja ülesannetel verify")
