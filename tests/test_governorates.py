
import csv
from pathlib import Path

from scripts.validate_governorates import validate_governorates, DATA_FILE


def test_governorates_dataset_passes_validation():
    validate_governorates()


def test_governorates_count_is_19():
    with DATA_FILE.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 19


def test_arabic_governorate_names_are_unique():
    with DATA_FILE.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    names = [row["governorate_name_ar"].strip() for row in rows]

    assert len(names) == len(set(names))


def test_english_governorate_names_are_unique():
    with DATA_FILE.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    names = [row["governorate_name_en"].strip() for row in rows]

    assert len(names) == len(set(names))


def test_halabja_is_included():
    with DATA_FILE.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    names = [row["governorate_name_ar"] for row in rows]

    assert "حلبجة" in names
    
def test_all_governorate_records_have_complete_names():
    with DATA_FILE.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    for row in rows:
        assert row["governorate_name_ar"].strip()
        assert row["governorate_name_en"].strip()
        
