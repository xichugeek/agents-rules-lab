"""Reference solution for the synthetic order lab."""
import argparse
import json
from pathlib import Path

from legacy import normalize_customer


def summarize(lines, *, unique=False):
    totals = {}
    seen_ids = set()
    for line in lines:
        if not line.strip():
            continue
        order_id, customer, cents = line.strip().split(",")
        if unique:
            order_id = order_id.strip()
            if order_id in seen_ids:
                continue
            seen_ids.add(order_id)
        name = normalize_customer(customer)
        totals[name] = totals.get(name, 0) + int(cents)
    return totals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    parser.add_argument("--unique", action="store_true")
    args = parser.parse_args()
    lines = args.path.read_text(encoding="utf-8").splitlines()
    print(json.dumps(summarize(lines, unique=args.unique), sort_keys=True))


if __name__ == "__main__":
    main()
