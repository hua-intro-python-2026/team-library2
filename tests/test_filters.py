from app.filters import loans_of

def test_two_loans_of_maria():
    loans = [{"title": "Dune", "member": "maria", "days_kept": 20},
             {"title": "Emma", "member": "nikos", "days_kept": 5},
             {"title": "Ulysses", "member": "maria", "days_kept": 14}]
    assert [l["title"] for l in loans_of(loans, "maria")] == ["Dune", "Ulysses"]

def test_member_with_no_loans():
    assert loans_of([{"title": "Emma", "member": "nikos", "days_kept": 5}], "zoe") == []

def test_empty_list():
    assert loans_of([], "maria") == []