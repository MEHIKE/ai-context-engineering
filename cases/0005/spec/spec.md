# Spec: tellimuse tühistamine

## Nõuded
- R1. WHEN tellimus tühistatakse, THE SYSTEM SHALL panna staatuseks CANCELLED ja saata ühe e-kirja.
      Kontroll: test_r1
- R2. WHEN tellimus on juba CANCELLED, THE SYSTEM SHALL mitte saata uut e-kirja.
      Kontroll: test_r2
- R3. WHEN tellimus on SHIPPED, THE SYSTEM SHALL tagasi lükata tühistamine ValueErrori'ga.
      Kontroll: test_r3
- R4. Kas PAID tellimust saab tühistada? Vastus: jah, aga e-kiri saadetakse ainult ühe korra. [kinnitatud]
