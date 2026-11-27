
import csv
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "processed"
    / "governorates.csv"
)

REQUIRED_COLUMNS = {
    "governorate_name_ar",
    "governorate_name_en",
    "administrative_status",
    "notes",
}


def validate_governorates():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    with DATA_FILE.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not REQUIRED_COLUMNS.issubset(reader.fieldnames or []):
            raise ValueError("Missing required CSV columns")

        rows = list(reader)

    if len(rows) != 19:
        raise ValueError(f"Expected 19 records, found {len(rows)}")

    arabic_names = [row["governorate_name_ar"].strip() for row in rows]
    english_names = [row["governorate_name_en"].strip() for row in rows]

    if any(not name for name in arabic_names + english_names):
        raise ValueError("Governorate names cannot be empty")

    if len(set(arabic_names)) != len(arabic_names):
        raise ValueError("Duplicate Arabic governorate names")

    if len(set(english_names)) != len(english_names):
        raise ValueError("Duplicate English governorate names")

    if "حلبجة" not in arabic_names:
        raise ValueError("Halabja is missing from the dataset")

    print("Validation passed: 19 governorate records.")


if __name__ == "__main__":
    validate_governorates()
  
