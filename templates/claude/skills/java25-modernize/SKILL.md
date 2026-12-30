---
name: java25-modernize
description: Java 25 erinevused Java 21-st. Kasuta, kui sihtversioon on 25 (pom release 25 või toolchain 25). Lisab 22 kuni 25 finaalsed funktsioonid, eemaldatud API-d ja 25 lõksud. Eeldab skilli java-modernize. Ei muuda faile.
---

# java25-modernize

Eeldus: skill `java-modernize` (16 kuni 21 mustrid) kehtib ka 25 korral. See skill lisab ainult erinevused: 22 kuni 25 finaalsed funktsioonid, eemaldatud API-d ja käitumise muutused. Skill ei muuda faile.

## 1. Sihtversioon

Kinnita sihtversioon 25 (Maven `maven.compiler.release`, Gradle `options.release` või toolchain). Kui sihtversioon on 21, kasuta ainult `java-modernize`. Kui sihtversioon on 22 kuni 24, soovita ainult selle versiooni finaalseid funktsioone ja ütle, et see skill kirjeldab 25.

## 2. Uued finaalsed funktsioonid

| Vana muster | Uus muster | Versioon | Risk | Kontroll |
|---|---|---|---|---|
| `ThreadLocal` kasutaja või tenandi kontekstiks | `ScopedValue`: `ScopedValue.where(USER, u).run(...)` | 25 (preview 21 kuni 24) | testi vaja | `--release 25` kompileerub ilma liputa, käivitus annab väärtuse |
| `super(requirePositive(v))` abimeetodiga | kontroll otse konstruktori alguses enne `super(...)`, ilma `this`-viiteta | 25 (preview 22 kuni 24) | ohutu | `--release 25` kompileerub, käivitus annab 3 |
| `catch (NumberFormatException e)`, kus `e` ei kasutata; lambda, mille parameetrit ei kasutata | `_` | 22 (preview 21) | ohutu | `--release 21` annab `unnamed variables are not supported in -source 21`; 25 kompileerub ilma liputa |
| käsitsi tükeldamine alamlisteks (fikseeritud aken) | `stream().gather(Gatherers.windowFixed(n))` | 24 (`Gatherers` puudub 21-s) | testi vaja | 25 käivitus annab `[[1, 2], [3, 4], [5]]`; 21 ei leia `Gatherers`-it |

## 3. Preview 25-s: ära soovita tootmiskoodi

- Primitive types in patterns (JEP 507): kolmas preview. Ilma `--enable-preview`-ta viga `primitive patterns are a preview feature and are disabled by default`.
- Stable Values (JEP 502): preview. Ilma liputa viga `StableValue is a preview API and is disabled by default`.
- Structured Concurrency (JEP 505): viies preview.
- Vector API (JEP 508): incubator.
- Compact source files (JEP 512) on finaalne, aga mõeldud esimesele programmile ja skriptidele. Business-koodi see ei puuduta, ära soovita.

## 4. Eemaldatud ja aegunud (kontrolli oma koodi)

- `Thread.suspend()`, `Thread.resume()`, `ThreadGroup.suspend()`, `ThreadGroup.resume()`, `ThreadGroup.stop()`: eemaldatud JDK 23-s. Asenda kooperatiivse tühistamisega (`interrupt`, `ExecutorService.shutdownNow`). Risk: testi vaja.
- String Templates (`STR."..."`, JEP 430 ja 459): eemaldatud 23-s. Asenda `String.format` või text blockiga.
- `sun.misc.Unsafe` mälumeetodid: for removal JDK 23-s (JEP 471). Asenda VarHandle (JEP 193) või Foreign Function & Memory API (JEP 454).
- `Object.finalize()` (JEP 421, alates 18): for removal. Asenda `Cleaner`-iga või try-with-resources.

## 5. Käitumise muutused

- Virtuaallõimed ja `synchronized`: alates 24 ei kinnita `synchronized` virtuaallõime kandjalõime (pinning). Vana `ReentrantLock` workaround, mis tehti ainult pinningu pärast, on `testi vaja`.

## 6. Lõksud (kontrollitud javac 25 ja 21 peal, 2026-12-29)

- `ScopedValue.get()` ilma sidumata viskab `NoSuchElementException`, `ThreadLocal` andis `null`. Kui `null` on oodatav, kasuta `isBound()`-i (kontrollitud java 25 peal).
- `ScopedValue` ei päri lõimi automaatselt. Lõim, mis luuakse `run`-i sees, ei näe väärtust (kontrollitud java 25 peal: `child thread bound: false`). Kui kood loob lõime või `ExecutorService`-i, edasta väärtus parameetrina.
- `ScopedValue` on muutumatu ja kehtib ainult `run` või `call` ulatuses. `set` ja `remove` vahel käiv `ThreadLocal` kood tuleb ümber kirjutada, mitte lihtsalt asendada.
- `import module java.base;` (JEP 511) kompileerub 25-s ilma liputa, 21-s mitte: `module imports are not supported in -source 21`. Allikad lahknevad staatuses, testi tulemus on finaalne. Ära lisa 21 sihtversiooniga koodi.
- Preview funktsioon kompileerub ainult `--enable-preview` lipuga. Kui build lisab lipu, tee see teadlikult ja ära jäta toodangusse.

## 7. Protsess

1. Kinnita sihtversioon 25 (punkt 1).
2. Käi üle `java-modernize` reeglid. Need kehtivad ka 25-s.
3. Otsi 25-spetsiifilisi mustreid: `ThreadLocal`, konstruktor, kus `super(` kutsub abimeetodit, `catch (... e)` kus `e` ei kasutata, käsitsi tükeldamine, `Thread.suspend`, `resume` või `stop`, `STR.`, `sun.misc.Unsafe`, `ReentrantLock` virtuaallõimedega, `finalize`.
4. Märgi risk nagu `java-modernize` (`ohutu`, `testi vaja`, `ettepanek`). Preview funktsioone ära soovita.
5. Vasta samade veergudega ja lisa veerg "kontroll" (javac, Oracle, allikas).

## Reeglid

- Soovitus on ainult finaalne funktsioon sihtversioonis. Preview ei ole soovitus.
- Moderniseerimine ei muuda käitumist. Kui muudab, märgi `testi vaja`.
- Ära lisa muid parandusi. Need on reviewer'i töö.

<!-- Versioon: 1.2, 2026-12-29 -->
