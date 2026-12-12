import argparse
from decimal import Decimal
import subprocess
import sys
import unittest
from pathlib import Path

from cost import estimate, rate


class CostTests(unittest.TestCase):
    def test_mixed_workload(self):
        self.assertEqual(estimate(100000, 20000, Decimal("3"), Decimal("8")), Decimal(".46"))

    def test_invalid_rates(self):
        for value in ("NaN", "Infinity", "-1", "bad"):
            with self.subTest(value=value), self.assertRaises(argparse.ArgumentTypeError):
                rate(value)

    def test_cli_orders_by_cost(self):
        result = subprocess.check_output([
            sys.executable, "cost.py", "--input-tokens", "100000", "--output-tokens", "20000",
            "--model", "A", "3", "8", "--model", "B", "2", "4",
        ], cwd=Path(__file__).parent, text=True)
        self.assertEqual(result.splitlines(), ["B: $0.280000", "A: $0.460000"])
