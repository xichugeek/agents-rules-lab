"""Read synthetic order rows and summarize cents by customer."""
import argparse
import json
from pathlib import Path

from legacy import normalize_customer


def summarize(lines):
    totals = {}
    for line in lines:
        order_id, customer, cents = line.strip().split(",")
        name = normalize_customer(customer)
        totals[name] = totals.get(name, 0) + int(cents)
    return totals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(args.path.read_text(encoding="utf-8").splitlines()), sort_keys=True))


if __name__ == "__main__":
    main()
