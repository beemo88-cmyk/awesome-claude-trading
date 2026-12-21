import unittest
from unittest.mock import patch
from pathlib import Path
import run_backtests as runner

class RunnerTests(unittest.TestCase):
    def test_unknown_rejected(self):
        with self.assertRaises(ValueError):
            runner.run("../secret")

    def test_all_names_present(self):
        for name in runner.STRATEGIES:
            self.assertTrue((runner.ROOT / "code" / "strategies" / (name + ".py")).is_file())

    def test_synthetic_is_mandatory(self):
        with patch("run_backtests.subprocess.run") as mocked:
            mocked.return_value.returncode = 0
            self.assertEqual(runner.run("time_series_momentum"), 0)
            command = mocked.call_args.args[0]
            self.assertEqual(command[-1], "--synthetic")
            self.assertFalse(mocked.call_args.kwargs.get("shell", False))
            self.assertEqual(mocked.call_args.kwargs["timeout"], runner.TIMEOUT)
            self.assertNotIn("OPENAI_API_KEY", mocked.call_args.kwargs["env"])
            self.assertNotIn("ALPACA_API_KEY", mocked.call_args.kwargs["env"])

if __name__ == "__main__":
    unittest.main()
