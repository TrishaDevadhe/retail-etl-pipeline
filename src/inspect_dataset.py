
import csv
from pathlib import Path

DATA_DIR = Path("data/raw/olist")

for file_path in sorted(DATA_DIR.glob("*.csv")):

    print("\n" + "=" * 70)
    print(f"FILE: {file_path.name}")
    print("=" * 70)

    with open(
        file_path,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        print("\nCOLUMNS:")
        print(reader.fieldnames)

        row_count = sum(1 for _ in reader)

        print(f"\nTOTAL RECORDS: {row_count:,}")
