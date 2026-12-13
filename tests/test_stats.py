from app.stats import total_late_fees

def test_max_fee():
    loans = [
        {"title": "Dune", "member": "maria", "days_kept": 50}
    ]
    assert total_late_fees(loans, 14) == 5.00