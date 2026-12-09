import subprocess
import sys
import unittest
from pathlib import Path

from mf25_unlock import get_network_unlock_code


class CalculatorTests(unittest.TestCase):
    def test_synthetic_vectors(self):
        self.assertEqual(get_network_unlock_code("000000000000000"), "88888888")
        self.assertEqual(get_network_unlock_code("999999999999999"), "00000000")
        self.assertEqual(get_network_unlock_code("123456789012345"), "95097454")

    def test_invalid_input(self):
        for value in (None, 123, "", "1" * 14, "1" * 16, "1" * 14 + "x", "١" * 15, "１" * 15):
            with self.subTest(value=value), self.assertRaises(ValueError):
                get_network_unlock_code(value)

    def test_cli(self):
        script = Path(__file__).resolve().parents[1] / "mf25_unlock.py"
        result = subprocess.run([sys.executable, str(script), "999999999999999"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "00000000\n")
        result = subprocess.run([sys.executable, str(script), "invalid"], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
