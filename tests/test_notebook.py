"""Tests for the data helpers defined inside lstm-bitcoin-prediction.ipynb.

The helper cells (the ones that only define functions and literal constants) are executed
straight out of the notebook file, so these tests always run the code a reader would run.
They need pandas and numpy only. No network access, no Keras.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import ast
import json
import os
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

NOTEBOOK = Path(__file__).resolve().parent.parent / 'lstm-bitcoin-prediction.ipynb'

# The body CryptoCompare returned on 2026-12-10 for a request without an API key (HTTP 401).
KEY_REQUIRED_PAYLOAD = {
    'Data': {},
    'Err': {
        'type': 2,
        'message': 'API key required, please refer to the documentation at '
                   'https://developers.coindesk.com/',
        'http_status_code': 401,
    },
}

# Two candles in the shape `histoday` returned on 2026-12-10. The last two fields are text.
SUCCESS_PAYLOAD = {
    'Response': 'Success',
    'Data': [
        {'time': 1796688000, 'high': 48143.52, 'low': 46169.39, 'open': 47405.86,
         'volumefrom': 43446.14, 'volumeto': 2050088344.72, 'close': 47292.68,
         'conversionType': 'direct', 'conversionSymbol': ''},
        {'time': 1796774400, 'high': 51091.15, 'low': 46809.38, 'open': 47292.68,
         'volumefrom': 52582.08, 'volumeto': 2611451078.45, 'close': 50437.96,
         'conversionType': 'direct', 'conversionSymbol': ''},
    ],
}


def _is_literal(node):
    try:
        ast.literal_eval(node)
    except ValueError:
        return False
    return True


def load_helpers():
    """Execute every notebook cell that only defines functions or literal constants."""
    notebook = json.loads(NOTEBOOK.read_text(encoding='utf-8'))
    namespace = {'np': np, 'pd': pd, 'os': os}
    for cell in notebook['cells']:
        if cell['cell_type'] != 'code':
            continue
        source = ''.join(cell['source'])
        try:
            tree = ast.parse(source)
        except SyntaxError:
            continue  # cells with IPython magics such as %matplotlib
        body = tree.body
        only_definitions = all(
            isinstance(node, ast.FunctionDef)
            or (isinstance(node, ast.Assign) and _is_literal(node.value))
            for node in body
        )
        if only_definitions and any(isinstance(node, ast.FunctionDef) for node in body):
            exec(compile(tree, str(NOTEBOOK), 'exec'), namespace)
    return namespace


def synthetic_history(rows=120):
    """A deterministic daily price series with the columns the notebook trains on."""
    index = pd.date_range('2020-01-01', periods=rows, freq='D')
    close = 100 + np.arange(rows, dtype=float)
    return pd.DataFrame({
        'close': close,
        'high': close + 2,
        'low': close - 2,
        'open': close - 1,
        'volumefrom': 1000 + np.arange(rows, dtype=float),
        'volumeto': 100000 + 10 * np.arange(rows, dtype=float),
    }, index=index)


class NotebookHelpersTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.nb = load_helpers()

    def test_parse_history_reports_the_api_error(self):
        with self.assertRaises(RuntimeError) as raised:
            self.nb['parse_history'](KEY_REQUIRED_PAYLOAD)
        self.assertIn('API key required', str(raised.exception))

    def test_parse_history_keeps_only_numeric_price_columns(self):
        hist = self.nb['parse_history'](SUCCESS_PAYLOAD)
        self.assertEqual(
            list(hist.columns), ['close', 'high', 'low', 'open', 'volumefrom', 'volumeto'])
        self.assertEqual(str(hist.index[0].date()), '2026-12-08')
        self.assertEqual(hist['close'].iloc[1], 50437.96)
        # Zero-base normalisation divides every column by its first row. It only works
        # when no text column is left in the frame.
        windows = self.nb['extract_window_data'](hist, window_len=1, zero_base=True)
        self.assertEqual(windows.shape, (1, 1, 6))

    def test_normalise_min_max_scales_each_column_to_zero_one(self):
        frame = pd.DataFrame({'a': [1.0, 2.0, 3.0], 'b': [10.0, 30.0, 20.0]})
        scaled = self.nb['normalise_min_max'](frame)
        self.assertEqual(scaled['a'].tolist(), [0.0, 0.5, 1.0])
        self.assertEqual(scaled['b'].tolist(), [0.0, 1.0, 0.5])

    def test_prepare_data_shapes_and_targets(self):
        hist = synthetic_history(rows=120)
        window_len = 7
        train, test, X_train, X_test, y_train, y_test = self.nb['prepare_data'](
            hist, 'close', window_len=window_len, zero_base=True, test_size=0.1)
        self.assertEqual((len(train), len(test)), (108, 12))
        self.assertEqual(X_train.shape, (108 - window_len, window_len, 6))
        self.assertEqual(X_test.shape, (12 - window_len, window_len, 6))
        self.assertEqual(len(y_train), len(X_train))
        self.assertEqual(len(y_test), len(X_test))
        # Every window starts at zero, and the target is the close on the day after the
        # window, relative to the close on the window's first day.
        self.assertTrue((X_train[:, 0, :] == 0).all())
        self.assertAlmostEqual(y_train[0], 107.0 / 100.0 - 1)
        # The test rows come strictly after the training rows.
        self.assertLess(train.index.max(), test.index.min())


if __name__ == '__main__':
    unittest.main()
