import re, sys
lines = open(sys.argv[1], encoding="utf-8").read().splitlines()
steps = [l for l in lines if re.match(r"^- \[ \] S\d+", l)]
bad = [s for s in steps if "→ verify:" not in s]
out = [s for s in lines if s.startswith("## Mis ei sisaldu")]
if not steps: print("FAIL: sammud puuduvad"); sys.exit(1)
if bad:
    for s in bad: print("FAIL, verify puudub:", s[:70])
    sys.exit(1)
print(f"OK: {len(steps)} sammu, igal verify")
