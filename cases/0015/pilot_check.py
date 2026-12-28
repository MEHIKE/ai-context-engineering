import sys, re
t = open(sys.argv[1], encoding="utf-8").read()
left = len(re.findall(r"\[TÄIDA", t))
print(f"TÄIDA kohti alles: {left}")
if left:
    print("FAIL: täitmata kohad"); sys.exit(1)
print("OK: kõik kohad täidetud")
