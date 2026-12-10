# Contributing to lstm-bitcoin-prediction.ipynb

Bug reports, corrections and improvements to the notebook are welcome.

## Before you open a pull request

1. Run the tests. They execute the notebook's helper cells and need only pandas and numpy:

   ```bash
   pip install pandas numpy
   python -m unittest discover -s tests -v
   ```

2. For a bug fix, add a failing test to `tests/test_notebook.py` first, then change the notebook cell.
3. Keep the diff small. Do not re-run the whole notebook unless the change is about the results: a re-run replaces every saved output and embedded plot.
4. Never commit an API key. The notebook reads it from `CRYPTOCOMPARE_API_KEY`.
5. If a change alters the numbers quoted in the README, update the README, `llms.txt` and `llms-full.txt` in the same pull request.

## Reporting a bug

Open an issue with the cell that failed, the full error text, and your Python, pandas and Keras versions.

## License

The [LICENSE](LICENSE) reserves all rights. By submitting a contribution you agree that the copyright owner may use it in this project.

## Code of conduct

Please read and follow the [Code of Conduct](CODE_OF_CONDUCT.md).
