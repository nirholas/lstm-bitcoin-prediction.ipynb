# lstm-bitcoin-prediction.ipynb

<!-- three.ws:badges -->
[![GitHub stars](https://img.shields.io/github/stars/nirholas/lstm-bitcoin-prediction.ipynb?style=flat&logo=github)](https://github.com/nirholas/lstm-bitcoin-prediction.ipynb/stargazers) [![Last commit](https://img.shields.io/github/last-commit/nirholas/lstm-bitcoin-prediction.ipynb?style=flat)](https://github.com/nirholas/lstm-bitcoin-prediction.ipynb/commits) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat)](https://github.com/nirholas/lstm-bitcoin-prediction.ipynb/pulls) [![AI agent friendly](https://img.shields.io/badge/AI%20agents-AGENTS.md%20%2B%20llms.txt-6d5dfc?style=flat)](https://github.com/nirholas/lstm-bitcoin-prediction.ipynb/blob/HEAD/AGENTS.md)
<!-- /three.ws:badges -->

lstm-bitcoin-prediction.ipynb is a Jupyter notebook that trains a Keras LSTM neural network on daily BTC/USD candles from CryptoCompare to predict Bitcoin's next-day closing price, then compares the predicted daily returns with the actual ones.

It is one self-contained file: it downloads its own data, builds and trains the model, and plots the results. The saved outputs are committed, so you can read the whole run on GitHub without executing anything.

[Read the notebook on GitHub](lstm-bitcoin-prediction.ipynb) · [Open in Google Colab](https://colab.research.google.com/github/nirholas/lstm-bitcoin-prediction.ipynb/blob/master/lstm-bitcoin-prediction.ipynb)

## Quick start

```bash
git clone https://github.com/nirholas/lstm-bitcoin-prediction.ipynb.git
cd lstm-bitcoin-prediction.ipynb
pip install -r requirements.txt
export CRYPTOCOMPARE_API_KEY=your-key
jupyter notebook lstm-bitcoin-prediction.ipynb
```

Then run the cells top to bottom.

The data download needs an internet connection and a CryptoCompare API key. A request to the `histoday` endpoint without a key returns `401 API key required` (checked 2026-12-10); keys are issued at [developers.coindesk.com](https://developers.coindesk.com/). The notebook reads the key from the `CRYPTOCOMPARE_API_KEY` environment variable, or you can pass it directly: `fetch_history(api_key='your-key')`.

## What the notebook does

1. **Fetches data.** `fetch_history()` requests daily BTC/USD candles from the [CryptoCompare](https://min-api.cryptocompare.com/) `histoday` endpoint with `limit=2000` and keeps six numeric columns per day: `close`, `high`, `low`, `open`, `volumefrom`, `volumeto`.
2. **Splits** the series into train and test sets by time. The last 10% is the test set, with no shuffling across the split point.
3. **Windows the data.** The series becomes overlapping 7-day windows, each normalised to its own first row, so the model learns relative change instead of absolute price.
4. **Sets the target.** For every window the target is the close on the following day, relative to the close on the window's first day.
5. **Builds the model.** Keras `Sequential`: one `LSTM` layer (20 units), `Dropout` (0.25), `Dense(1)`, linear activation, compiled with MAE loss and the Adam optimizer.
6. **Trains** for 50 epochs at batch size 4, with `np.random.seed(42)` set first.
7. **Evaluates** with `sklearn.metrics.mean_absolute_error`, then plots actual against predicted prices and actual against predicted daily returns, including a version shifted by one day.

## Results in the saved run

The outputs stored in the notebook come from the original 2018 run (Python 3.6.4 according to the notebook metadata):

| | |
| --- | --- |
| Data | 2,001 daily candles, 2013-01-17 to 2018-07-10 |
| Training windows | 1,794 |
| Training loss after epoch 50 (MAE) | 0.0364 |
| Test MAE | 0.0367 |
| Correlation of predicted and actual daily returns | -0.09 |
| Same correlation with the prediction shifted back one day | 0.99 |
| Training speed | about 3 seconds per epoch |

Both MAE figures are measured on the normalised target (relative change against the first day of each 7-day window), not in dollars. The two correlations are the titles of the final scatter plots: the prediction matches the actual series almost perfectly once it is moved back by one day, which means the model is mostly repeating the latest known price. Running the notebook again downloads current data and replaces these outputs.

## Requirements

- Python 3
- Jupyter (Notebook or Lab)
- A CryptoCompare API key (see Quick start)

Python packages, as listed in [requirements.txt](requirements.txt):

```bash
pip install jupyter keras tensorflow scikit-learn pandas numpy matplotlib seaborn requests
```

`keras` needs a backend; `tensorflow` provides it.

## Tuning

All knobs live in one cell:

| Parameter | Default | Meaning |
| --- | --- | --- |
| `window_len` | 7 | Days of history per input window |
| `test_size` | 0.1 | Fraction of the series held out for testing |
| `zero_base` | `True` | Normalise each window to its first row |
| `lstm_neurons` | 20 | LSTM layer width |
| `epochs` | 50 | Training epochs |
| `batch_size` | 4 | Training batch size |
| `dropout` | 0.25 | Dropout rate after the LSTM layer |
| `loss` | `mae` | Loss function |
| `optimizer` | `adam` | Optimizer |

To model a different asset or quote currency, change the arguments in the download cell: `fetch_history(fsym=..., tsym=..., limit=...)`.

## Tests

The data helpers (download parsing, train/test split, windowing, normalisation) are tested straight from the notebook file. The tests need only pandas and numpy, and no network access:

```bash
pip install pandas numpy
python -m unittest discover -s tests -v
```

## FAQ

### What is lstm-bitcoin-prediction.ipynb?

A single Jupyter notebook that walks through time-series forecasting with an LSTM (long short-term memory) recurrent neural network in Keras, using the daily Bitcoin price in US dollars as the example series. It covers data download, a time-ordered train/test split, sliding-window normalisation, model definition, training, and evaluation plots.

### Does it need an API key?

Yes. The notebook downloads its data from the CryptoCompare `histoday` endpoint, which now rejects requests that carry no key (`401 API key required`). Set `CRYPTOCOMPARE_API_KEY` before starting Jupyter. The model and the rest of the notebook need no accounts or keys.

### Can an LSTM really predict the Bitcoin price?

Not in a way you can trade on, and the notebook measures that instead of hiding it. In the saved run the test MAE is low (0.0367) and the predicted price line sits close to the actual one. But the correlation between predicted and actual daily returns is -0.09, and it jumps to 0.99 when the prediction is shifted back by one day. The model has learned to output roughly the latest known price, so its forecast is the actual series delayed by a day. That is the usual outcome when a model sees only past prices, and it is why a good-looking price chart is not evidence of predictive power.

### Is this financial advice or a trading bot?

No. It is a machine-learning exercise. It places no orders, connects to no exchange, and makes no claim of a trading edge.

### Can I use a different coin, currency or window length?

Yes. Pass other symbols to `fetch_history(fsym=..., tsym=...)` and change `window_len` and the other values in the parameters cell. Everything downstream adapts to the data it is given.

### Can I run it in Google Colab?

Yes: [open the notebook in Colab](https://colab.research.google.com/github/nirholas/lstm-bitcoin-prediction.ipynb/blob/master/lstm-bitcoin-prediction.ipynb). Before the download cell, set the key with `import os; os.environ['CRYPTOCOMPARE_API_KEY'] = 'your-key'`.

### How long does training take?

About 3 seconds per epoch in the saved run, so roughly two and a half minutes for the default 50 epochs on a CPU. The training set is under 2,000 windows, so no GPU is needed.

### Can I reuse the code?

The repository is public to read, but the [LICENSE](LICENSE) reserves all rights. Reuse, modification or redistribution needs the copyright owner's permission.

## Disclaimer

This is a machine-learning exercise, not financial advice. Predicting price from historical price alone is not a trading edge. The returns plots are included so you can see how the model behaves out of sample.

## License

See [LICENSE](LICENSE). Copyright 2026 nirholas, all rights reserved.

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=nirholas/lstm-bitcoin-prediction.ipynb&type=Date)](https://www.star-history.com/#nirholas/lstm-bitcoin-prediction.ipynb&Date)

<!-- three.ws:growth -->
## Support the project

If lstm-bitcoin-prediction.ipynb saves you time, **[star it on GitHub](https://github.com/nirholas/lstm-bitcoin-prediction.ipynb)**. Stars are how other developers and AI agents find the repositories worth trusting, and they cost you one click.

Know someone who would use it? [Post on X](https://twitter.com/intent/tweet?text=LSTM%20Bitcoin%20price%20prediction%3A%20a%20Jupyter%20notebook%20that%20trains%20a%20Keras%20LSTM%20on%20daily%20BTC%2FUSD%20candles&url=https%3A%2F%2Fgithub.com%2Fnirholas%2Flstm-bitcoin-prediction.ipynb) · [Share on Bluesky](https://bsky.app/intent/compose?text=LSTM%20Bitcoin%20price%20prediction%3A%20a%20Jupyter%20notebook%20that%20trains%20a%20Keras%20LSTM%20on%20daily%20BTC%2FUSD%20candles%20https%3A%2F%2Fgithub.com%2Fnirholas%2Flstm-bitcoin-prediction.ipynb) · [Share on LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fgithub.com%2Fnirholas%2Flstm-bitcoin-prediction.ipynb) · [Submit to Hacker News](https://news.ycombinator.com/submitlink?u=https%3A%2F%2Fgithub.com%2Fnirholas%2Flstm-bitcoin-prediction.ipynb&t=LSTM%20Bitcoin%20price%20prediction%3A%20a%20Jupyter%20notebook%20that%20trains%20a%20Keras%20LSTM%20on%20daily%20BTC%2FUSD%20candles) · [Share on Reddit](https://www.reddit.com/submit?url=https%3A%2F%2Fgithub.com%2Fnirholas%2Flstm-bitcoin-prediction.ipynb&title=LSTM%20Bitcoin%20price%20prediction%3A%20a%20Jupyter%20notebook%20that%20trains%20a%20Keras%20LSTM%20on%20daily%20BTC%2FUSD%20candles)

## Built for AI agents too

Coding agents and LLM tooling can read this repo directly: [AGENTS.md](./AGENTS.md), [llms.txt](./llms.txt), [llms-full.txt](./llms-full.txt). Point an agent at `https://github.com/nirholas/lstm-bitcoin-prediction.ipynb` and it has the context it needs.

## More from the same author

- [All repositories by nirholas](https://github.com/nirholas/nirholas#readme): the full catalog, grouped by topic
- [three.ws](https://three.ws): the platform for 3D AI agents with Solana wallets, a skill marketplace and x402 payments
- Questions or ideas: [open an issue](https://github.com/nirholas/lstm-bitcoin-prediction.ipynb/issues) or [start a discussion](https://github.com/nirholas/lstm-bitcoin-prediction.ipynb/discussions)

## Contributors

[![Contributors](https://contrib.rocks/image?repo=nirholas/lstm-bitcoin-prediction.ipynb)](https://github.com/nirholas/lstm-bitcoin-prediction.ipynb/graphs/contributors)

<!-- /three.ws:growth -->
