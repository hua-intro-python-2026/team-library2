import app
from app.rules import is_late

def test_app_package_imports():
    assert app is not None

def test_is_late1():
    assert is_late(20,15)==True
   
def test_is_late2():
    assert is_late(10,15)==False

def test_is_late3():
    assert is_late(15,15)==False
