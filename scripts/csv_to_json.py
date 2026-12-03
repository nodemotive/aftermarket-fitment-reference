#!/usr/bin/env python3
"""Generate the fitment reference JSON array from the canonical CSV."""

import csv
import json
from pathlib import Path

DATASET = Path(__file__).resolve().parents[1] / "data" / "fitment-oe-reference.csv"
FIELDS = (
    "make", "model", "chassis_code", "year_start", "year_end",
    "part_category", "position", "oe_number", "reference_url",
)


def main() -> None:
    records = []
    with DATASET.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("unexpected fitment CSV header")
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"CSV line {reader.line_num} does not have nine fields")
            try:
                start = int(row["year_start"])
                end = int(row["year_end"])
            except ValueError as error:
                raise ValueError(f"CSV line {reader.line_num} has an invalid year") from error
            if start > end:
                raise ValueError(f"CSV line {reader.line_num} has a reversed year range")
            row["year_start"] = start
            row["year_end"] = end
            records.append(row)

    with DATASET.with_suffix(".json").open("w", encoding="utf-8", newline="\n") as output:
        json.dump(records, output, ensure_ascii=False, indent=2)
        output.write("\n")


if __name__ == "__main__":
    main()
