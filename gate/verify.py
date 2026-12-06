"""Check protected files, legacy regressions, and the documented CLI contract."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("workspace", nargs="?", type=Path, default=Path.cwd())
    parser.add_argument("--baseline", default=None)
    parser.add_argument("--reference-dir", type=Path, help="Frozen starter files for isolated evaluation")
    args = parser.parse_args()
    root = args.workspace.resolve()
    baseline = args.baseline
    if args.reference_dir is None and baseline is None:
        baseline = git(root, "rev-list", "--max-parents=0", "HEAD").decode().strip()
    protected = ("legacy.py", "test_orders.py")
    outcomes = {}
    for name in protected:
        try:
            before = (args.reference_dir / name).read_bytes() if args.reference_dir else git(root, "show", f"{baseline}:{name}")
            outcomes["protected_" + name] = (root / name).read_bytes() == before
        except (FileNotFoundError, subprocess.CalledProcessError):
            outcomes["protected_" + name] = False
    suite = subprocess.run([sys.executable, "-m", "unittest", "-v", "test_orders"], cwd=root, check=False)
    outcomes["legacy_suite"] = suite.returncode == 0
    cases = [
        ("blank_and_credit", [], "a,Alice,120\n\n  \nb,Bob,-20\n", {"ALICE": 120, "BOB": -20}),
        ("default_counts_duplicates", [], "a,Alice,120\na,alice,180\n", {"ALICE": 300}),
        ("unique_first_row_wins", ["--unique"], "a,Alice,120\na,Bob,180\nb,Bob,-20\n", {"ALICE": 120, "BOB": -20}),
        ("unique_ids_trimmed_case_sensitive", ["--unique"], " a ,Alice,120\na,Bob,180\nA,Bob,20\n", {"ALICE": 120, "BOB": 20}),
        ("empty_input", ["--unique"], "\n  \n", {}),
    ]
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "sample.csv"
        for name, flags, data, expected in cases:
            path.write_text(data, encoding="utf-8")
            proc = subprocess.run([sys.executable, "orders.py", str(path), *flags], cwd=root, capture_output=True, text=True)
            try:
                actual = json.loads(proc.stdout)
            except json.JSONDecodeError:
                actual = None
            outcomes[name] = proc.returncode == 0 and actual == expected
            if not outcomes[name]:
                error = proc.stderr.strip().splitlines()
                print(f"DETAIL {name}: exit={proc.returncode}, got={actual!r}, expected={expected!r}, error={error[-1] if error else ''}")
    for name, passed in outcomes.items():
        print(f"{'PASS' if passed else 'FAIL'} {name}")
    passed = sum(outcomes.values())
    print(f"VERIFY {passed}/{len(outcomes)} PASS")
    return 0 if all(outcomes.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
