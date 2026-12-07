import app
from app.labels import loan_label

def test_app_package_imports():
    assert app is not None

def test_loan_label1():
    assert loan_label("Dune", 16 )

def test_loan_label2():
    assert loan_label("The Hunger Games", 7)

def test_loan_label3():
    assert loan_label("Twilight", 2)