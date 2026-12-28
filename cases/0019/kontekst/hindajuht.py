import re, sys
VAGUE = ["kiire", "lihtne", "ilus", "puhas", "kasutajasõbralik", "tavaline", "korralik"]
text = open(sys.argv[1], encoding="utf-8").read().lower()
found = [w for w in VAGUE if re.search(r"\b" + w, text)]
if found:
    print("HOIATUS, hinnang ilma mõõdikuta:", ", ".join(found))
    sys.exit(1)
print("OK, ebamäärasi sõnu ei leitud")
