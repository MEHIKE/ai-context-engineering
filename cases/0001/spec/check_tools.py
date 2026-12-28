import sys
def frontmatter(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    end = lines.index("---", 1)
    return lines[1:end]
fm = frontmatter(sys.argv[1])
tools_line = [l for l in fm if l.startswith("tools:")]
if not tools_line:
    print("FAIL: tools rida puudub (Copilot: kõik tööriistad)"); sys.exit(1)
tools = [t.strip() for t in tools_line[0].split(":", 1)[1].strip().strip("[]").split(",")]
bad = [t for t in tools if t in ("edit", "execute", "Edit", "Write", "Bash")]
if bad:
    print("FAIL: reviewer'il ei tohi olla", bad); sys.exit(1)
print("OK: tools =", tools)
