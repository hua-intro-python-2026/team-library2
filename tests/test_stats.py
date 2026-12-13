from app.stats import total_late_fees

def test_max_fees():
    loans = [
        {"title": "Dune", "member": "maria", "days_kept": 50}
    ]
    assert total_late_fees(loans, 14) == 5.00

def test_no_fees():
    loans = [
        {"title" : "Dune", "member" : "maria", "days_kept" : 5}
    ]
    assert total_late_fees(loans, 14) == 0.00

def test_min_fees():
    loans =  [
        {"titel" : "Dune", "member" : "maria", "days_kept" : 15}
    ]
    assert total_late_fees(loans, 14) == 0.20