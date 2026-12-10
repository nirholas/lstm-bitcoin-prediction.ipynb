# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Fixed

- The data download works again. CryptoCompare now rejects `histoday` requests without an API key (`401 API key required`), which made the notebook fail in its second cell. The notebook reads the key from `CRYPTOCOMPARE_API_KEY` and reports the API's own error message when a request fails.
- Current API responses include text columns (`conversionType`, `conversionSymbol`) that broke the per-window normalisation. Only the six numeric price and volume columns are kept, the same columns the saved 2018 run trained on.
- `normalise_min_max` referenced an undefined name (`data`) and raised `NameError` when called.

### Added

- `tests/test_notebook.py`, which runs the notebook's data helpers with pandas and numpy only.
- `requirements.txt`.
- A title and introduction cell in the notebook, and a README section with the figures from the saved run, a quick start and an FAQ.

### Changed

- `llms.txt`, `llms-full.txt`, `AGENTS.md`, `SECURITY.md` and `CONTRIBUTING.md` describe this notebook instead of template text. Links that pointed at a `main` branch now point at `master`. The license is stated as all rights reserved everywhere.

## [0.1.0] - 2026-11-11

### Added

- Initial release: the LSTM notebook with saved outputs.
