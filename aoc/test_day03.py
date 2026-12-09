from day03 import part1


def test_one_square():
    example = """#...#
.....
.....
.....
#...#"""
    assert part1(example) == 1


def test_five_squares():
    example = """#.#.#
.....
#.#.#
.....
#.#.#"""
    assert part1(example) == 5


def test_thirty_squares():
    example = """#####
#####
#####
#####
#####"""
    assert part1(example) == 30