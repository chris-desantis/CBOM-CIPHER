# First CBOM scan

From the repository root, with Python 3.9 or newer and a compatible version of cryptography:

```sh
python -m pip install -r requirements.txt
python samples/crypto_demo.py
python scan_fixture.py samples/crypto_demo.py > reports/crypto-demo.cdx.json
```

The fixture ran successfully. The scan returned six unique algorithms, matching
the expected set: AES-GCM, ECDSA, MD5, RSA-PSS, SHA-1, and SHA-256.
The generated JSON passed validation against the [CycloneDX 1.6 JSON schema](https://cyclonedx.org/schema/bom-1.6.schema.json).

[Open the generated CBOM](crypto-demo.cdx.json) to see the source lines for each finding.
MD5 and SHA-1 are deliberate legacy examples used on synthetic data.

The scanner matches six specific call patterns in Python source. Coverage is
limited to those patterns and does not resolve aliases, indirect calls, or
cryptography inside dependencies. The source locations are recorded as
custom CycloneDX properties.
