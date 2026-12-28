import sys
rows = [l.split("|") for l in open(sys.argv[1], encoding="utf-8").read().splitlines() if l.strip() and not l.startswith("#")]
bad = [r[0].strip() for r in rows if len(r) < 4 or not r[2].strip() or not r[3].strip()]
if bad:
    print("FAIL: faasidel puudub AC või verify:", ", ".join(bad)); sys.exit(1)
print(f"OK: {len(rows)} faasi, igal AC ja verify")
