import pytest

from aoc2026.day01 import part1, part2


@pytest.fixture(name="example")
def example_fixture() -> str:
    return """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_part1(example):
    assert part1(example) == 186276


def test_part2(example):
    assert part2(example) == 193050
