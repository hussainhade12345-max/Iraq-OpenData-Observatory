
import csv
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "processed"
    / "population_estimates_2023.csv"
)


def load_population_data():
    with DATA_FILE.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def test_population_dataset_has_18_records():
    assert len(load_population_data()) == 18


def test_all_population_estimates_are_positive():
    for row in load_population_data():
        assert int(row["population_estimate"]) > 0


def test_all_records_refer_to_2023():
    for row in load_population_data():
        assert row["year"] == "2023"


def test_governorate_names_are_unique():
    rows = load_population_data()

    arabic_names = [row["governorate_name_ar"] for row in rows]
    english_names = [row["governorate_name_en"] for row in rows]

    assert len(arabic_names) == len(set(arabic_names))
    assert len(english_names) == len(set(english_names))


def test_population_values_are_numeric():
    for row in load_population_data():
        assert row["population_estimate"].isdigit()
        
