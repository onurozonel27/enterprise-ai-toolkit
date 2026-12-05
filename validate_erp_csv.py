"""Validate a UTF-8 ERP export against a simple material master schema."""

import argparse
import csv
import sys
from pathlib import Path

REQUIRED_COLUMNS = ("material_id", "description", "base_unit")


def validate(path, delimiter):
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source, delimiter=delimiter, strict=True)
        headers = rows.fieldnames or []
        missing = [column for column in REQUIRED_COLUMNS if column not in headers]
        if missing:
            return ["Missing columns: " + ", ".join(missing)]
        if len(set(headers)) != len(headers):
            return ["Duplicate column names"]

        errors = []
        seen = set()
        for row in rows:
            line = rows.line_num
            if None in row or None in row.values():
                errors.append(f"Line {line}: unexpected number of fields")
                continue
            for column in REQUIRED_COLUMNS:
                if not row[column].strip():
                    errors.append(f"Line {line}: {column} is blank")
            material_id = row["material_id"].strip()
            if material_id in seen:
                errors.append(f"Line {line}: duplicate material_id {material_id!r}")
            if material_id:
                seen.add(material_id)

        if rows.line_num == 1:
            errors.append("No data rows")
        return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--delimiter", choices=(",", ";"), default=",")
    args = parser.parse_args()
    try:
        errors = validate(args.csv_file, args.delimiter)
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Could not read CSV: {error}", file=sys.stderr)
        return 2

    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("ERP export passed validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
