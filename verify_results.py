"""Check the classification extract against the V12 benchmark totals."""
import csv
import runpy
from collections import Counter
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "results" / "classifications.csv"
    with source.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    ids = {row["id"] for row in rows}
    counts = Counter(row["classification"] for row in rows)
    inconsistent = [
        row["id"] for row in rows
        if (int(row["failed_count"]) > 0) != (row["classification"] == "FAIL")
        or (row["classification"] == "NOT VERIFIED" and int(row["unverified_count"]) < 1)
    ]
    if len(ids) != 985 or len(rows) != 985 or counts != {"FAIL": 619, "NOT VERIFIED": 366} or inconsistent:
        raise SystemExit(f"Unexpected results: {len(ids)} unique of {len(rows)}, {counts}, {inconsistent}")
    print("Verified 985 unique configurations: 619 failed, 366 unverified.")

    data = runpy.run_path(str(source.parents[1] / "docs" / "check.py"))
    if {tuple(row[k] for k in rows[0]) for row in data["designs"]} != {tuple(row.values()) for row in rows}:
        raise SystemExit("Extract differs from original designs")

if __name__ == "__main__":
    main()
