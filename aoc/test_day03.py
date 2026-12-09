from day03 import part1, part2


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


def test_part2_diamond():
    example = """..#..
.....
#...#
.....
..#.."""
    assert part2(example) == 1


def test_part2_six():
    example = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""
    assert part2(example) == 6


def test_part2_full_7x7():
    example = "\n".join(["#######"] * 7)
    assert part2(example) == 196
