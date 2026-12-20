from app.storage import load_records


def test_load_valid_records(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("title,member,days_kept\nDune,maria,20\nEmma,nikos,5\nUlysses,maria,14\n", encoding="utf-8", )
    assert load_records(data) == [
        {"title": "Dune", "member": "maria", "days_kept": 20},
        {"title": "Emma", "member": "nikos", "days_kept": 5},
         {"title": "Ulysses", "member": "maria", "days_kept": 14},]


def test_header_only(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("title,member,days_kept\n", encoding="utf-8")
    assert load_records(data) == []


def test_bad_row_is_skipped(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("title,member,days_kept\nDune,maria,20\nEmma,nikos,seven\n", encoding="utf-8")
    assert load_records(data) == [{"title": "Dune", "member": "maria", "days_kept": 20}]