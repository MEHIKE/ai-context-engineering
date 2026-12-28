import sys, re, glob
prompt = open(sys.argv[1], encoding="utf-8").read()
testid = set(re.findall(r"def (test_\w+)", "".join(open(f, encoding="utf-8").read() for f in glob.glob("test_*.py"))))
viidatud = [t for t in testid if t in prompt]
if not viidatud:
    print("FAIL: prompt ei viita ühelegi testile nimepidi"); sys.exit(1)
print("OK: viitab testile:", ", ".join(viidatud)); sys.exit(0)
