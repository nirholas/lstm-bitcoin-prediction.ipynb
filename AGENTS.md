# AGENTS.md

Guidance for coding agents and LLM tools working in this repository.

## What this repository is

One Jupyter notebook, `lstm-bitcoin-prediction.ipynb`, that trains a Keras LSTM on daily BTC/USD candles from CryptoCompare to predict the next day's closing price. There is no package, no build step and no web site. The default branch is `master`.

## Layout

- `lstm-bitcoin-prediction.ipynb`: the whole project. nbformat 4.2, saved outputs from the original 2018 run are committed on purpose.
- `tests/test_notebook.py`: executes the notebook's helper cells (cells that only define functions and literal constants) and tests them.
- `requirements.txt`: packages needed to run the notebook.
- `llms.txt`, `llms-full.txt`: summaries for LLM tools. Regenerate `llms-full.txt` when the README or the notebook code changes.

## Commands

```bash
# Test the data helpers (needs pandas and numpy only, no network, no Keras)
pip install pandas numpy
python -m unittest discover -s tests -v

# Run the notebook itself
pip install -r requirements.txt
export CRYPTOCOMPARE_API_KEY=your-key
jupyter notebook lstm-bitcoin-prediction.ipynb
```

There is no linter or formatter configured.

## Rules for changes

- Edit the notebook as JSON with one-space indentation and a trailing newline (the format Jupyter writes), so diffs stay small. Do not re-run it just to change code: that replaces the committed 2018 outputs and their embedded plots.
- Keep helper cells pure: a cell that defines functions must not also call the network or train the model, otherwise the tests cannot load it.
- Fix bugs test-first: add a failing case to `tests/test_notebook.py`, then change the notebook cell.
- The data download needs an API key (`CRYPTOCOMPARE_API_KEY`). Never commit a key, and never hardcode one in a cell.
- Do not describe the notebook as a trading signal or as open source. The README states what it measures, and the LICENSE reserves all rights.
- Numbers quoted in the README (candle count, date range, MAE, epoch time) come from the saved outputs. If the outputs change, update the README, `llms.txt` and `llms-full.txt` in the same commit.
