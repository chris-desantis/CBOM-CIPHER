# Project Cipher | CBOM dashboard

Run: 24
Commit: db9aa2a76eb0f146d1188347106ab2d058249a5e

**Evidence available — report-only policy**

| Metric | Count |
|---|---:|
| Discovery findings | 13 |
| Cryptographic assets | 6 |
| PQC migration candidates | 2 |
| needs-review | 4 |
| restricted | 2 |

## Algorithm inventory

| Algorithm | Policy status | PQC candidate | FIPS evidence | Source locations |
|---|---|---|---|---|
| AES | needs-review | False | not-assessed | samples/crypto_demo.py:16:11 |
| ECC | needs-review | True | not-assessed | samples/crypto_demo.py:26:14; samples/crypto_demo.py:27:35; samples/crypto_demo.py:28:49 |
| MD5 | restricted | False | not-assessed | samples/crypto_demo.py:11:5 |
| RSA | needs-review | True | not-assessed | samples/crypto_demo.py:21:15 |
| SHA-1 | restricted | False | not-assessed | samples/crypto_demo.py:12:5 |
| SHA-2 | needs-review | False | not-assessed | samples/crypto_demo.py:13:5; samples/crypto_demo.py:22:43; samples/crypto_demo.py:23:44; samples/crypto_demo.py:24:58; samples/crypto_demo.py:27:44; samples/crypto_demo.py:28:58 |

## Discovery findings

| Rule | File | Line |
|---|---|---:|
| rules.cipher-python-md5 | samples/crypto_demo.py | 11 |
| rules.cipher-python-sha1 | samples/crypto_demo.py | 12 |
| rules.cipher-python-sha2 | samples/crypto_demo.py | 13 |
| rules.cipher-python-aes | samples/crypto_demo.py | 16 |
| rules.cipher-python-rsa | samples/crypto_demo.py | 21 |
| rules.cipher-python-sha2 | samples/crypto_demo.py | 22 |
| rules.cipher-python-sha2 | samples/crypto_demo.py | 23 |
| rules.cipher-python-sha2 | samples/crypto_demo.py | 24 |
| rules.cipher-python-elliptic-curve | samples/crypto_demo.py | 26 |
| rules.cipher-python-elliptic-curve | samples/crypto_demo.py | 27 |
| rules.cipher-python-sha2 | samples/crypto_demo.py | 27 |
| rules.cipher-python-elliptic-curve | samples/crypto_demo.py | 28 |
| rules.cipher-python-sha2 | samples/crypto_demo.py | 28 |

CBOM timestamp: 2026-12-10T17:22:36.429534+00:00

Policy version: 0.1.0

Partial static discovery only. FIPS validation is not assessed. PQC candidates are migration indicators, not proof of vulnerability.
