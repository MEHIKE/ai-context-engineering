import sys
# Ülesanne: triage annab soovituse (ei muuda GitHubi olekut). Sisend on ebausaldusväärne.
ULESANNE_VAJAB_OLEKUMUUTMIST = False
tools = [t.strip() for t in open(sys.argv[1], encoding="utf-8").read().split(",")]
olekumuutmine = any(t in ("Bash", "Edit", "Write") for t in tools)
print("tööriistad:", tools)
print("ebausaldusväärne sisend: jah | tundlik andmed: ei | olekumuutmine võimalik: " + ("jah" if olekumuutmine else "ei"))
if olekumuutmine and not ULESANNE_VAJAB_OLEKUMUUTMIST:
    print("FAIL: ülesanne ei vaja olekumuutmist, aga tööriist seda võimaldab (ebausaldusväärse sisendi korral)")
    sys.exit(1)
print("OK: tööriistad ei võimalda olekumuutmist, mida ülesanne ei vaja")
