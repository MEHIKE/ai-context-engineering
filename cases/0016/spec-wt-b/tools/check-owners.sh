#!/usr/bin/env bash
# Kontrollib, et agent muutis ainult talle antud faile.
#
# Kasutamine (repo juurest):
#   tools/check-owners.sh fail1 [fail2 ...]
#
# Lubatud on ainult loetletud failid. Kui git status näitab muud muudatust,
# kirjutab skript selle välja ja lõpetab koodiga 1. Uus kataloog loetakse
# ühe kirjena (näiteks "?? uus/"), seega lisa kataloog loetellu sellisel kujul.
# Koodid: 0 = kõik lubatud, 1 = lubamatu muudatus, 2 = vale kasutus.

set -euo pipefail

if [ "$#" -eq 0 ]; then
  echo "Kasutus: $0 fail1 [fail2 ...]" >&2
  exit 2
fi

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Viga: see kaust ei ole git repo" >&2
  exit 2
fi

lubatud=("$@")
probleeme=0

while IFS= read -r rida; do
  [ -z "$rida" ] && continue
  fail="${rida:3}"
  ok=0
  for l in "${lubatud[@]}"; do
    if [ "$fail" = "$l" ]; then
      ok=1
      break
    fi
  done
  if [ "$ok" -eq 0 ]; then
    echo "LUBAMATU muudatus: $fail"
    probleeme=1
  fi
done < <(git status --porcelain)

if [ "$probleeme" -eq 0 ]; then
  echo "OK: kõik muudatused on lubatud failid."
fi
exit "$probleeme"
