---
name: java-pqc
description: Java post-quantum (PQ) valmiduse kontroll, read-only. Kasuta, kui küsitakse krüptograafia PQ valmidust, RSA või EC inventuuri, vanade TLS versioonide kontrolli või migratsiooni prioriteete. Ei muuda faile.
---

# java-pqc

Eeldus: projektis on Java kood ja build-fail (`pom.xml` või `build.gradle(.kts)`). Skill ei muuda faile. Krüptomuudatuse teeb inimene ja testid käivitab verify.

## 1. Versioon ja PQ tugi

Leia sihtversioon Maven `maven.compiler.release` või Gradle `options.release` järgi. Siis vaata tabelit. Tabel on katsetatud JDK 21, 25 ja 26 peal (2026-12-30). JDK 27 rida on otsingu põhjal, katsetamata.

| JDK | ML-KEM (FIPS 203) | ML-DSA (FIPS 204) | Hübriid TLS (X25519MLKEM768) | SLH-DSA (FIPS 205) |
|---|---|---|---|---|
| 21 | ei | ei | ei | ei |
| 24 | jah (JEP 496) | jah (JEP 497) | ei | ei (JEP-id seda ei hõlma) |
| 25 | jah | jah | ei, vaikimisi grupid ilma selleta | ei (testitud) |
| 26 | jah | jah | ei, vaikimisi grupid ilma selleta | ei (testitud) |
| 27 | jah (eeldatav) | jah (eeldatav) | jah (JEP 527, otsing) | ei kontrollitud |

Kui sihtversioon on 21, ütle, et PQ API-d ei ole. Soovita ainult JDK 24+ funktsioone ja märgi need versiooninõudega.

## 2. Inventuur: otsi koodist

Grep-mustrid ja nende tähendus:

- `KeyPairGenerator.getInstance("RSA"` või `"EC"` või `"DH"` või `"X25519"`: võtmete genereerimine, klassikaline krüpto.
- `KeyAgreement.getInstance("ECDH"` või `"X25519"` või `"DH"`: võtmevahetus.
- `Signature.getInstance("SHA256withRSA"` või `"SHA256withECDSA"`: allkiri.
- `Cipher.getInstance("RSA`: RSA krüpteerimine.
- `SSLContext.getInstance("TLSv1.1"` või `"TLSv1"` või `"SSL"`: vanad protokollid. Kõige suurem risk, need kontrolli esimesena.
- `KeyGenerator.getInstance("AES"` ja `init(` väärtus: AES-256 jääb. Väiksem võti on eraldi leid.
- `jdk.tls.namedGroups` või `jdk.tls.disabledAlgorithms` süsteemiomadus: seadistus, mis mõjutab TLS gruppe ja algoritme.

## 3. Klassifikatsioon ja prioriteet

- **Võtmevahetus** (ECDH, X25519, DH, RSA-KEM): migratsiooni esimene prioriteet. Eelista hübriidi, kus klassikaline ja ML-KEM kombineeritakse. JDK 24 kuni 26: ML-KEM rakenduse tasemel (`javax.crypto.KEM`). TLS hübriid on JDK 27-st. Saladuste ühendamiseks kasuta `javax.crypto.KDF` (HKDF-SHA256, JDK 25 jah, JDK 21 ei).
- **Allkirjad** (RSA, ECDSA): järgmine prioriteet. ML-DSA on JDK 24+ rakenduse allkirjadeks (sisemised tokenid, failid). Avalike veebisertifikaatide kohta ära tee muudatust ainult Java-koodi põhjal. CA-de tugi ei ole kinnitatud.
- **Sümmeetriline** (AES-256, SHA-256): jäta alles. Lühema võtme leid on eraldi.

## 4. Lõksud

- Kyber ja ML-KEM ei ole omavahel ühilduvad. Ära sega versioone ühes süsteemis.
- ML-DSA-65 allkiri on 3309 baiti ja ML-KEM-768 krüptogramm 1088 baiti (katsetatud). Need mõjutavad JWT päiseid, sertifikaadiahelaid, andmebaasi veerge ja API payload'e. Testi suurust, enne kui muudad.
- ML-DSA vaikeparameeter on ML-DSA-65. Kui kood määrab parameetri, kontrolli seda.
- Ära kirjuta PQ algoritmi ise. Kasuta JCA ja JSSE API-sid.
- JDK 25 ja 26 TLS klient ei paku hübriidi vaikimisi. Ära eelda PQ kaitset enne, kui oled JDK 27 peal handshake'i kontrollinud.
- Ära väida, et süsteem on PQ-kindel, kui ainult osa liiklusest või võtmetest on migreeritud.

## 5. Protsess

1. Leia sihtversioon (punkt 1) ja vaata tabelit.
2. Käi läbi grep-mustrid (punkt 2).
3. Klassifitseeri iga leid: võtmevahetus, allkiri, sümmeetriline või protokoll.
4. Kontrolli versioonivärava: kas soovitatav funktsioon on sihtversioonis?
5. Vasta tabeliga: fail:rida, praegu, klass, soovitus, versioon, risk (`ohutu`, `testi vaja` või `ettepanek`).

## Reeglid

- Read-only. Ei muuda ega genereeri krüptokoodi.
- Krüptomuudatus on alati `ettepanek` või `testi vaja`, mitte `ohutu`.
- Vanad TLS versioonid (1.1 ja vanem) on kõrge risk, mitte PQ-leid.
- Ära lisa muid turvaleide. Need kuuluvad security agendile.

<!-- Versioon: 1.1, 2026-12-30 -->
