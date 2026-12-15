import pytest

from fuel import convert, gauge


def test_convert():
    assert convert("1/2") == 50
    assert convert("1/3") == 33
    assert convert("2/3") == 67
    assert convert("0/1") == 0
    assert convert("1/1") == 100


def test_convert_value_error():
    with pytest.raises(ValueError):
        convert("cat/4")
    with pytest.raises(ValueError):
        convert("1.5/2")
    with pytest.raises(ValueError):
        convert("3/2")


def test_convert_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")


def test_gauge():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(2) == "2%"
    assert gauge(50) == "50%"
    assert gauge(98) == "98%"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
