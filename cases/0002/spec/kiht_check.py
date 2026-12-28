import os, sys
root = sys.argv[1]
bad = 0
for line in open("reeglid.txt", encoding="utf-8").read().splitlines():
    if not line.strip():
        continue
    rid, rest = line.split(" ", 1)
    parts = rest.split("|"); meta = parts[-1].strip()
    koht = meta.split("=")[1]
    if koht.startswith("~"):
        print(f"SKIP {rid}: kasutajatasand ({koht}), ei ole selles repos")
        continue
    if os.path.exists(os.path.join(root, koht)):
        print(f"OK   {rid}: {koht}")
    else:
        print(f"FAIL {rid}: fail puudub kohas {koht}")
        bad += 1
sys.exit(1 if bad else 0)
