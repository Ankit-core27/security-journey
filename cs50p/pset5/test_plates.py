from plates import is_valid


def test_start_letters():
    assert (
        is_valid("CS50")
    )  # starts with letters: CS50 (what should it return?)
    assert not is_valid("50CS")  # starts with a number: 50CS


def test_length():
    assert not is_valid("H")  # too short: H
    assert not is_valid("OUTATIME")  # too long: OUTATIME
    assert is_valid("AAA222")  # exactly 6 characters: AAA222


def test_numbers_at_end():
    assert is_valid("CS50")  # numbers at the end: CS50
    assert not is_valid("AAA22A")  # letter after a number: AAA22A


def test_first_number_zero():
    assert not is_valid("CS05")  # CS05


def test_punctuation():
    assert not is_valid("PI3.14")  # PI3.14
