#!/bin/bash
grep -q "^Muudatus: kavatsus" "$1" && echo "OK: kavatsuse muutus, versioon $(grep ^Versioon "$1" | cut -d' ' -f2)" && exit 0
grep -q "^Muudatus: parandus" "$1" && echo "OK: vea parandus, spec ei muutu" && exit 0
echo "FAIL: muutus ei ole liigitatud (kavatsus või parandus)"; exit 1
