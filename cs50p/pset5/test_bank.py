from bank import value


def test_hello():
    assert value("Hello") == 0


def test_h():
    assert value("hey") == 20


def test_other():
    assert value("whats up") == 100


def test_tricky():
    assert value("  ") == 100  # only spaces (your idea ✅)
    assert value("   hello") == 0  # leading spaces
    assert value("HEY") == 20  # capitals
