import pytest

from aoc2026.day08 import part1, part2


@pytest.fixture(name="example")
def example_fixture():
    return """Seed: abcde
Password start: 60
Password length: 8
"""


def test_part1(example):
    assert part1(example) == "dceacbed"


def test_part2(example):
    assert part2(example) == "edebcaac"
