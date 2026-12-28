Veebipood: Spring Boot 3 (Java 21), PostgreSQL 16.

## Käsud
- Ehitus ja testid: ./gradlew build
- Enne lõpetamist: ./gradlew check

## Reeglid
- Ära muuda db/migration faile. Lisa uus Flyway migratsioon.
- common/legacy/ kasutab vana XML-konfi. Uus kood seda ei kopeeri.
