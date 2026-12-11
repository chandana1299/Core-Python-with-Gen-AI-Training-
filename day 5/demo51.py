
import pytest

def f1(a1, a2):
    return int(a1) + int(a2)

def f2(a1):
    return a1.upper()

def test_f1():
    assert f1(10, 20) == 30
    print("Addition successful!")

def test_f2():
    assert f2("hello") == "HELLO"
    print("Uppercase successful!")

if __name__ == "__main__":
    pytest.main(["-v", "-s", __file__])
