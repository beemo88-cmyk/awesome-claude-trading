"""Run the course's reviewed strategy entry points on synthetic data only."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
STRATEGIES = [
    "momentum_cross_sectional",
    "short_term_reversal",
    "low_volatility",
    "betting_against_beta",
    "pairs_trading",
    "turn_of_month",
    "overnight_vs_intraday",
    "time_series_momentum",
    "gtaa_trend_filter",
    "dual_momentum",
    "risk_parity",
    "volatility_targeting",
    "crypto_trend"
]
TIMEOUT = 120

def run(name):
    if name not in STRATEGIES:
        raise ValueError("Unknown strategy")
    parent = ROOT / "code" / "strategies"
    script = parent / (name + ".py")
    if script.resolve() != script or not script.is_file():
        raise ValueError("Missing or redirected strategy file")
    # Pass no inherited API credentials. This is hygiene, not a network sandbox.
    with tempfile.TemporaryDirectory(prefix="quant-synthetic-") as temp:
        env = {"PATH": os.defpath, "HOME": temp, "TMPDIR": temp,
               "MPLCONFIGDIR": temp, "PYTHONUTF8": "1", "PYTHONNOUSERSITE": "1"}
        print(f"=== {name}: SYNTHETIC / not a forecast ===", flush=True)
        try:
            return subprocess.run([sys.executable, str(script), "--synthetic"],
                                  cwd=temp, env=env, timeout=TIMEOUT,
                                  check=False).returncode
        except subprocess.TimeoutExpired:
            print(f"{name}: timed out", file=sys.stderr)
            return 124

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--list", action="store_true")
    choice.add_argument("--all", action="store_true")
    choice.add_argument("--strategy", choices=STRATEGIES)
    args = parser.parse_args()
    if args.list:
        print("\n".join(STRATEGIES))
        return 0
    names = STRATEGIES if args.all else [args.strategy]
    failures = []
    for name in names:
        try:
            status = run(name)
        except (ValueError, OSError) as exc:
            print(f"{name}: {exc}", file=sys.stderr)
            status = 1
        if status != 0:
            failures.append(name)
    print(f"Completed {len(names)-len(failures)}/{len(names)}; failures: {', '.join(failures) or 'none'}")
    return int(bool(failures))

if __name__ == "__main__":
    sys.exit(main())
