#!/usr/bin/env python3
"""Normalize common 10-character Toyota and Hyundai OE numbers."""

import argparse
import re

OE_PATTERN = re.compile(r"[0-9]{5}[A-Za-z0-9]{5}")


def normalize_oe(value: str, *, hyphenated: bool = False) -> str:
    """Return the compact OE number or its five-plus-five display form."""
    compact = "".join(value.split()).replace("-", "")
    if OE_PATTERN.fullmatch(compact) is None:
        raise ValueError("expected five digits followed by five ASCII letters or digits")
    normalized = compact.upper()
    return f"{normalized[:5]}-{normalized[5:]}" if hyphenated else normalized


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", help="OE number to normalize")
    parser.add_argument("--hyphenated", action="store_true", help="display as XXXXX-XXXXX")
    args = parser.parse_args()
    try:
        print(normalize_oe(args.number, hyphenated=args.hyphenated))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
