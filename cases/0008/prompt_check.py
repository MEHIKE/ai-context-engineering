import sys
t = open(sys.argv[1], encoding="utf-8").read()
osad = ["Ebaõnnestus:", "Tõene:", "Keelatud:"]
puudu = [o for o in osad if o not in t]
if puudu:
    print("FAIL: puudu osad:", ", ".join(puudu)); sys.exit(1)
print("OK: kõik kolm osa on olemas")
