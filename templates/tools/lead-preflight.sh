#!/usr/bin/env bash
# Kontrollib lead'i eeldusi enne esimest tööd. Ei muuda midagi.
#
# Kasutamine (repo juurest):
#   tools/lead-preflight.sh docs/plans/AAAA-KK-PP-pilet.md [--copilot]
#
# Koodid: 0 = kõik olemas, 1 = midagi puudu (loetletud), 2 = vale kasutus.

set -uo pipefail

if [ "$#" -lt 1 ]; then
  echo "Kasutus: $0 plaan.md [--copilot]" >&2
  exit 2
fi

plan="$1"
copilot=0
[ "${2:-}" = "--copilot" ] && copilot=1
puudu=0

ok()   { echo "OK      $1"; }
miss() { echo "PUUDU   $1"; puudu=1; }

for f in docs/lead/LEAD.md tasks/todo.md docs/stack.md tools/check-owners.sh; do
  if [ -f "$f" ]; then ok "$f"; else miss "$f"; fi
done

if [ -f docs/handover.md ]; then ok "docs/handover.md"; else echo "LOOB    docs/handover.md (lead loob töö alguses, ei peata)"; fi

if [ -f CLAUDE.md ] || [ -f AGENTS.md ]; then
  ok "CLAUDE.md või AGENTS.md"
else
  miss "CLAUDE.md või AGENTS.md"
fi

if [ -f "$plan" ]; then
  ok "$plan"
else
  miss "$plan"
fi

if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  untracked=$(git status --porcelain | grep '^??' || true)
  if [ -n "$untracked" ]; then
    echo "HOIATUS kohalikud untracked failid (lisa .gitignore või hoia repo-st väljas):"
    echo "$untracked" | sed 's/^/          /'
  fi
else
  miss "git repo"
fi

# Agendifailid: ainult need, mida plaan nimetab omanikuna (omanike tabel või 'omanik:' rida)
if [ -f "$plan" ]; then
  owners=$(grep -iE 'omanik|^\|' "$plan" | grep -owE 'analyst|architect|backend|frontend|implementer|optimizer|reviewer|security|sql|tester' | sort -u || true)
  for a in $(echo reviewer $owners | tr ' ' '\n' | sort -u); do
    if [ "$copilot" -eq 1 ]; then f=".github/agents/$a.agent.md"; else f=".claude/agents/$a.md"; fi
    if [ -f "$f" ]; then ok "agent $a ($f)"; else miss "agent $a ($f)"; fi
  done
fi

if [ "$puudu" -eq 0 ]; then
  echo "OK: eeldused on olemas."
else
  echo "PEATU: puudu on eeldusi. Teata kasutajale kõik puudujäänud ja ära alusta."
fi
exit "$puudu"
