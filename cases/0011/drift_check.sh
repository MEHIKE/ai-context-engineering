#!/bin/bash
cd "$1" || exit 2
a=$(ls claude/agents | sed 's/\.md$//' | sort); g=$(ls github/agents | sed 's/\.agent\.md$//' | sort)
echo "arvud: claude=$(echo "$a" | wc -l | tr -d ' ') github=$(echo "$g" | wc -l | tr -d ' ')"
if [ "$a" = "$g" ]; then echo "OK: nimed ühtivad"; exit 0; else echo "DRIFT: nimed erinevad"; diff <(echo "$a") <(echo "$g"); exit 1; fi
