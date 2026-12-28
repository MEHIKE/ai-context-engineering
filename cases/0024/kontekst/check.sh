#!/bin/bash
if grep -q "tools/lint.sh" .github/skills/speckit-specify/SKILL.md; then echo "OK: kohandus alles"; exit 0; else echo "FAIL: kohandus kadunud"; exit 1; fi
