import sys
t = open(sys.argv[1], encoding="utf-8").read()
nouded = ["Otsus:", "Põhjus:", "Mõõdik:", "Ülevaatus:"]
puudu = [n for n in nouded if n not in t]
if puudu:
    print("FAIL: otsuses puuduvad:", ", ".join(puudu)); sys.exit(1)
print("OK: neli osa on olemas"); sys.exit(0)
