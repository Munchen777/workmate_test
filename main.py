import argparse

from tabulate import tabulate

from reports import (
    BaseReport,
    get_report,
)
from utils import read_csv_files


def parse_cli() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="YouTube video metrics report generator")
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Path(s) to CSV file(s) with video metrics",
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Report type to generate (e.g. clickbait)",
    )
    return parser.parse_args()


def main():
    namespace = parse_cli()

    try:
        files_rows: list[dict] = read_csv_files(namespace.files)
    except FileNotFoundError as error:
        print(f"Error:", error)
        exit(1)

    try:
        report: BaseReport = get_report(namespace.report)
    except FileNotFoundError as error:
        print(f"Error:", error)
        exit(1)

    filtered_rows: list[dict] = report.filter(files_rows)
    sorted_rows: list[dict] = report.sort(filtered_rows)
    columns: set[str] = report.columns()

    table: list[list[str]] = [
        [row[col] for col in columns]
        for row in sorted_rows
    ]
    print(tabulate(table, headers=columns))


if __name__ == "__main__":
    main()
