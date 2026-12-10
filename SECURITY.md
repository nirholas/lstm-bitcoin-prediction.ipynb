# Security Policy

This repository is a single Jupyter notebook. It runs locally, places no orders and stores no credentials. The only secret involved is your own CryptoCompare API key, which the notebook reads from the `CRYPTOCOMPARE_API_KEY` environment variable.

## Reporting a vulnerability

Do not open a public issue. Report it privately through GitHub:
[open a private security advisory](https://github.com/nirholas/lstm-bitcoin-prediction.ipynb/security/advisories/new).

Include the steps to reproduce and the affected cell or file. Please allow reasonable time for a fix before disclosing.

## Things worth reporting

- An API key or other secret committed to the notebook or its saved outputs.
- A notebook cell that executes untrusted content from the downloaded data.
- A dependency in `requirements.txt` with a known vulnerability that affects running the notebook.

## Supported versions

Only the current `master` branch is maintained.

<!-- pq-crypto:start -->
## Cryptography and post-quantum readiness

Reviewed 2026-12-10 against NIST FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA), NIST IR 8547 and NSA CNSA 2.0.

| Area | What this repository uses | Quantum status |
|---|---|---|
| Transport (Python) | Python's `ssl` module uses the OpenSSL it was built against. | X25519MLKEM768 needs OpenSSL 3.5 or later: Debian trixie (the current `python:*-slim` base) or Alpine 3.22+. Bookworm-based images ship OpenSSL 3.0 and cannot negotiate it. |
| Keys and signatures | A scan with three.ws `pq-scan` finds no key exchange, signature or wallet key code in this repository. | Nothing to migrate beyond the transport above. |

Dates that apply: NIST IR 8547 (final, October 2026) deprecates quantum-vulnerable signatures and key establishment (RSA, ECDSA, EdDSA, ECDH) after 2030 and disallows them after 2035, and disallows 112-bit symmetric ciphers in 2030. CNSA 2.0 requires quantum-resistant algorithms in new US National Security System acquisitions from 2027-01-01. AES-256 and SHA-256 or stronger keep their security margin against quantum search.

Report a weakness in this section the same way as any other vulnerability. To re-run the scan: `node scripts/pq-scan.mjs <path-to-this-repo>` from [nirholas/three.ws](https://github.com/nirholas/three.ws).
<!-- pq-crypto:end -->
