import csv
from pathlib import Path


def read_csv_files(paths: list[str]) -> list[dict]:
    """
    Читает строки из CSV файлов и записывает в rows
    """
    rows: list[dict] = []
    for path_str in paths:
        path = Path(path_str)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {path_str}")

        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows.extend(list(reader))

    return rows
