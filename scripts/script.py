import csv
from collections import defaultdict
from tabulate import tabulate
import argparse

def read_csv(path):
    with open(path) as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    return rows

def read_many_csv(paths):
    all_rows = []
    for path in paths:
        rows = read_csv(path)
        all_rows.extend(rows)
    return all_rows

def generate_performance_report(rows):
    sums = defaultdict(float)
    counts = defaultdict(int)

    for r in rows:
        pos = r["position"]
        perf = r["performance"]

        try:
            perf_value = float(perf)
        except ValueError:
            continue

        sums[pos] += perf_value
        counts[pos] += 1

    result = []
    for pos in sums:
        avg = round(sums[pos] / counts[pos], 2)
        print(avg)
        result.append({
            "position": pos,
            "average_performance": avg
        })

    result.sort(key=lambda x: -x["average_performance"])

    return result


def print_table(report):
    table = [
        [row["position"], row['average_performance']]
        for row in report
    ]
    print(tabulate(table, headers=["Position", "Average Performance"]))


def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True, choices=["performance"])

    return parser.parse_args()


def main():
    args = parse_args()

    try:
        data = read_many_csv(args.files)
    except FileNotFoundError as e:
        print(f"File not found: {e}")
        return

    if args.report == "performance":
        report = generate_performance_report(data)
        print_table(report)

if __name__ == "__main__":
    main()