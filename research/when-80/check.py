"""Reproduce When 80 Doesn't Mean the Same with Python 3.10+."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent
CODE = ROOT / "code"
EXPECTED = ROOT / "expected"
GRIDS = (
    ("check_small.py", "validation.json"),
    ("verify.py", "verification.json"),
    ("adversarial.py", "stress.json"),
    ("enumerate_examples.py", "examples.json"),
)


def run_python(script, *, capture=False):
    return subprocess.run(
        [sys.executable, "-B", "-E", "-s", script], cwd=CODE, text=True,
        check=True, stdout=subprocess.PIPE if capture else None,
    )


def test_examples(verbose):
    # Discovery should never silently succeed on an incomplete extraction.
    sys.dont_write_bytecode = True
    suite = unittest.defaultTestLoader.discover(str(CODE))
    count = suite.countTestCases()
    if count < 50:
        raise SystemExit(f"Found {count} tests. This release needs at least 50. Check the extraction.")
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2 if verbose else 1).run(suite)
    if not result.wasSuccessful() or result.skipped:
        raise SystemExit("At least one check failed or was skipped.")


def check_grids():
    for script, filename in GRIDS:
        print(f"Recomputing {filename} with {script} ...", flush=True)
        expected = json.loads((EXPECTED / filename).read_text(encoding="utf-8"))
        actual = json.loads(run_python(script, capture=True).stdout)
        if actual != expected:
            raise SystemExit(f"Mismatch in {filename}. Run code/{script} to inspect the output.")
        print(f"  Matched {filename}.")
    print("All four result files reproduced. The two overlapping Table 4 grids cover 443,984 checks.")


def check_lemmas():
    executable = shutil.which("z3")
    if not executable:
        raise SystemExit("Optional --z3 needs the Z3 executable on PATH. Other checks use only Python.")
    out = subprocess.run([executable, "lemmas.smt2"], cwd=CODE, text=True,
                         stdout=subprocess.PIPE, check=True)
    if out.stdout.split() != ["unsat"] * 13:
        raise SystemExit("Unexpected solver output: " + out.stdout)
    print("13 arithmetic queries returned unsat.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="regenerate and check all four grids")
    parser.add_argument("--z3", action="store_true", help="check 13 arithmetic claims with Z3")
    parser.add_argument("-v", "--verbose", action="store_true", help="list each test")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.error("Use Python 3.10 or newer.")
    run_python("examples.py")
    print("\nChecking examples, algorithms and public totals ...", flush=True)
    test_examples(args.verbose)
    if args.full:
        check_grids()
    if args.z3:
        check_lemmas()
    print("The pilot check covers published totals only. Individual records are private.")


if __name__ == "__main__":
    main()
