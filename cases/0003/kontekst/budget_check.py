import re, sys
t = open(sys.argv[1], encoding="utf-8").read().splitlines()
probs = []
if len(t) > 200: probs.append(f"rida {len(t)} > 200")
steps = [l for l in t if re.match(r"^\d+\. ", l)]
if len(steps) > 5: probs.append(f"{len(steps)} nummerdatud sammu: protseduur, mine skilli")
notes = [l for l in t if l.startswith("- Muu märkus")]
if notes: probs.append(f"{len(notes)} read, mis ei ole reeglid (vaata: kas koodist leitav)")
if probs:
    print("FAIL:", "; ".join(probs)); sys.exit(1)
print(f"OK: {len(t)} rida, {len(steps)} sammu")
