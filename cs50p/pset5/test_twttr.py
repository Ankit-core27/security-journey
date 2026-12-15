from twttr import shorten


def test_lowercase():
    assert shorten("twitter") == "twttr"


def test_uppercase():
    assert shorten("HELLO") == "HLL"


def test_mixed():
    assert shorten("Hello") == "Hll"


def test_punctuation():
    assert shorten("what's your name?") == "wht's yr nm?"


def test_numbers():
    assert shorten("CS50") == "CS50"
