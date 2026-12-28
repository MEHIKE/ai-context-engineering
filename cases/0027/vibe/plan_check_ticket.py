import sys
t = open(sys.argv[1], encoding="utf-8").read().splitlines()
s1 = [l for l in t if l.startswith("- [ ] S1") or l.startswith("- [x] COMPLETED")]
if not s1:
    print("FAIL: plaanis puudub S1"); sys.exit(1)
if "test" not in s1[0].lower():
    print("FAIL: S1 ei ole test (bugi korral peab esimene samm olema punane test)"); sys.exit(1)
print("OK: S1 on test (bugi: esimene samm on punane test)"); sys.exit(0)
