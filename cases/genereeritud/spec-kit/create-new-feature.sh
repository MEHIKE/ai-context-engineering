#!/bin/bash
# GENEREERITUD NÄIDE (kursuse jaoks, mitte spec-kit'i originaal).
# Loob specs/NNN-nimi/ ja kirjutab .specify/feature.json. Sinu versioonis võib see olla teistsugune.
set -e
name="$1"
mkdir -p specs .specify
last=$(ls specs 2>/dev/null | sed -n 's/^\([0-9][0-9][0-9]\)-.*/\1/p' | sort | tail -1)
num=$(printf "%03d" $(( 10#${last:-0} + 1 )))
dir="specs/${num}-${name}"
mkdir -p "$dir"
touch "$dir/spec.md"
printf '{"feature_directory":"%s"}\n' "$dir" > .specify/feature.json
echo "$dir"
