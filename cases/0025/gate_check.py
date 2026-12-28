import sys
t = open(sys.argv[1], encoding="utf-8").read()
if "[küsi]" in t:
    print("GATE: review-spec: reject (lahtine küsimus, voog peatub)"); sys.exit(1)
print("GATE: review-spec: approve (kõik küsimused vastatud)")
