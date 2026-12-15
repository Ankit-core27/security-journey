from um import count


def test_one_word():
    assert count("um") == 1
    assert count("hello, um, world") == 1
    assert count("Um, thanks, um...") == 2


def test_inside_words():
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("umbrella") == 0


def test_case_and_punctuation():
    assert count("UM") == 1
    assert count("Um? UM! um.") == 3
    assert count("") == 0
