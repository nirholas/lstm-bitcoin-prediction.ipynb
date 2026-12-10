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
