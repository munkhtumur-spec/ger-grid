"""Verify the archived V12 result tables using only the standard library."""
import csv
import hashlib
from collections import Counter
from pathlib import Path

def load(name, digest):
    path = Path(__file__).resolve().parent / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Checksum mismatch in {name}")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

designs = load("designs.csv", "5ce5efb134fe7f0871f0f4861156b033afbb7939d22a2bb81ab30604d1f173a7")
front = load("pareto.csv", "5a9169bae69b87c80057005ae8013da11e08f96d83607043a4cd71dab12fc732")
counts = Counter(row["classification"] for row in designs)
if front or len({row["id"] for row in designs}) != 985 or counts != {"FAIL":619, "NOT VERIFIED":366}:
    raise SystemExit("Unexpected campaign results")
if sum("pit_kiosk_screen" in row["failed"] for row in designs) != 526:
    raise SystemExit("Unexpected separation screen count")
print("985 distinct designs, 619 failed, 366 unverified, 0 admitted. 526 failed the pit-kiosk screen.")
