#!/bin/bash
# GENEREERITUD NÄIDE (initializer-agent, esimene sessioon).
# Sisu sõltub stackist. See näide on Python. Sinu repos võib olla teine keskkond.
set -e
python3 -m venv .venv
echo "keskkond valmis: $(python3 --version)"
