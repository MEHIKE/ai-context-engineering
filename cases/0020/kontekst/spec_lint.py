import sys
text = open(sys.argv[1], encoding="utf-8").read()
open_q = [l for l in text.splitlines() if "[küsi]" in l]
if open_q:
    print(f"LAHENDAMATA: {len(open_q)} küsimus(t) ilma vastuseta")
    for l in open_q: print("  ", l.strip())
    sys.exit(1)
print("OK, kõik küsimused on vastatud")
