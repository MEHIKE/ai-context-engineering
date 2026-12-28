R1. WHEN kaal on 0 kuni 5 kg, THE SYSTEM SHALL tagastada 7.5. Kontroll: test_five_kg_flat_rate.
R2. WHEN kaal on üle 5 kg, THE SYSTEM SHALL arvutada 7.5 + (kaal - 5) * 1.2. Kontroll: test_seven_kg.
R3. Negatiivne kaal: praegu 0.0. Kas see jääb? [kinnitatud: jääb 0.0, otsus 2026-12-25, kasutaja]
R4. Migratsiooni ajal ei muudeta ühtegi vana väärtust. Kontroll: characterization_test.py roheline.
