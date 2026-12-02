import pytest

from aoc2026.day02 import part1, part2

example = [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]
example2 = [
    ("rybryb", 32),
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
]


@pytest.mark.parametrize("instructions,expected", example)
def test_part1(instructions, expected):
    assert part1(instructions) == expected


@pytest.mark.parametrize("instructions,expected", example2)
def test_part2(instructions, expected):
    assert part2(instructions) == expected
