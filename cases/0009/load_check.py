import json, sys
s = json.load(open(sys.argv[1], encoding="utf-8"))
allow = s.get("permissions", {}).get("allow", [])
deny = s.get("permissions", {}).get("deny", [])
probs = []
if any(a in ("Bash", "Bash(*)") or a.startswith("Bash(git *") for a in allow):
    probs.append("laiad allow-reeglid: " + ", ".join(a for a in allow if "*" in a or a == "Bash"))
if not any("git push" in d for d in deny):
    probs.append("deny puudub: git push")
if probs:
    print("FAIL:", "; ".join(probs)); sys.exit(1)
print("OK: allow", allow, "| deny", deny)
