import pytest

from aoc2026.day05 import part1


@pytest.fixture(name="example")
def example_fixture():
    return "[9] [*9] [/2] [1->9] [oct] [bksp]"


def test_part1(example):
    assert part1(example) == 4268
