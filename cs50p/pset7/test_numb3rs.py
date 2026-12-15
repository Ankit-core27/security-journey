from numb3rs import validate


def test_valid():
    assert validate("255.255.255.255")
    assert validate("0.0.0.0")
    assert validate("1.2.3.4")


def test_range():
    assert not validate("256.1.1.1")
    assert not validate("1.256.1.1")
    assert not validate("1.1.1.300")


def test_format():
    assert not validate("1.2.3")
    assert not validate("cat")
    assert not validate("1.2.3.4.5")
