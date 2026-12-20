def test_save_records_normal_case(tmp_path):
    test_file = tmp_path / "records.csv"
    records = [
        {"title": "Dune", "member": "maria", "days_kept": "20"},
        {"title": "Emma", "member": "nikos", "days_kept": "5"},
        {"title": "Ulysses", "member": "maria", "days_kept": "14"},
    ]
    count = save_records(records, test_file)
    assert count == 3
    lines = test_file.read_text(encoding="utf-8").splitlines()
    assert lines == [
        "title,member,days_kept",
        "Dune,maria,20",
        "Emma,nikos,5",
        "Ulysses,maria,14",
    ]

def test_save_records_header_only(tmp_path):
    test_file = tmp_path / "empty.csv"
    count = save_records([], test_file)
    assert count == 0
    lines = test_file.read_text(encoding="utf-8").splitlines()
    assert lines == ["title,member,days_kept"]

import pytest

from app.storage import save_records

def test_save_records_malformed_record(tmp_path):
    test_file = tmp_path / "broken.csv"
    records = [
        {"title": "Dune", "member": "maria", "days_kept": "20"},
        {"title": "Emma", "member": "nikos"},
        ]
    with pytest.raises(ValueError):
        save_records(records, test_file)