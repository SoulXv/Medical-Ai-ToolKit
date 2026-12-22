
import csv
import json
import argparse
import statistics
import math


def analyze_values(values):
    valid = []
    missing = 0
    invalid = 0

    for value in values:
        if value is None or str(value).strip().lower() in {
            "", "na", "n/a", "null", "none", "--"
        }:
            missing += 1
            continue

        try:
            number = float(value)
            if not math.isfinite(number):
                invalid += 1
                continue
            valid.append(number)
        except (ValueError, TypeError):
            invalid += 1

    result = {
        "total_rows": len(values),
        "valid_count": len(valid),
        "missing_count": missing,
        "invalid_count": invalid,
        "mean": None,
        "median": None,
        "minimum": None,
        "maximum": None,
        "sample_standard_deviation": None
    }

    if valid:
        result["mean"] = statistics.mean(valid)
        result["median"] = statistics.median(valid)
        result["minimum"] = min(valid)
        result["maximum"] = max(valid)

    if len(valid) >= 2:
        result["sample_standard_deviation"] = statistics.stdev(valid)

    return result


def analyze_csv_column(file_path, column):
    with open(file_path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or column not in reader.fieldnames:
            raise ValueError(f"Column '{column}' was not found.")

        values = [row[column] for row in reader]

    return analyze_values(values)


def main():
    parser = argparse.ArgumentParser(
        description="Analyze a numerical column in a biomedical CSV dataset."
    )
    parser.add_argument("file", help="Path to the CSV file")
    parser.add_argument("column", help="Column containing numerical values")

    args = parser.parse_args()

    try:
        report = analyze_csv_column(args.file, args.column)
        print(json.dumps(report, indent=4))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
