## Sammud
- [ ] S1 OrderService.cancel(id) muudab staatuse CANCELLED-iks → verify: ./gradlew test --tests "*OrderServiceTest.cancel*"
- [ ] S2 Tühistamine saadab OrderCancelledEvent'i → verify: ./gradlew test --tests "*OrderEventTest*"
- [ ] S3 Listener saadab ühe kirja → verify: ./gradlew test --tests "*EmailListenerTest*"
- [ ] S4 Integratsioonitest: kaks tühistust, üks kiri → verify: ./gradlew test --tests "*CancelEmailIT*"
- [ ] S5 Täis suite roheline → verify: ./gradlew check

## Mis ei sisaldu
- tühistamise tagasivõtmine
- kaupade tagastuse loogika

## Kinnitus
- kinnitatud: jah, kasutaja, 2026-12-25
