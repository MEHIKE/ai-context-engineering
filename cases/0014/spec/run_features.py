import json, subprocess
features = json.load(open("feature-list.json"))
for f in features:
    r = subprocess.run(f["verify"], shell=True, capture_output=True)
    f["passes"] = (r.returncode == 0)
    print(f'{f["id"]}  passes={str(f["passes"]).lower():5}  {f["kirjeldus"]}')
json.dump(features, open("feature-list.json", "w"), ensure_ascii=False, indent=2)
