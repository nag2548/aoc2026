import pytest

from aoc2026.day09 import part1

example = [
    (
        """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""",
        """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J""",
        1853455,
    ),
]


@pytest.mark.parametrize("data,expected,print_time", example)
def test_part1(data, expected, print_time):
    assert part1(data) == (expected, print_time)
