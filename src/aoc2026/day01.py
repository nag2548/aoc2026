from collections import Counter
from math import prod

from aoc2026.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    return prod(
        [item for item, _ in Counter(map(int, input_data.splitlines())).most_common(3)]
    )


def part2(input_data: str) -> int:
    return prod(
        [
            item
            for item, _ in Counter(map(int, input_data.splitlines())).most_common()[-3:]
        ]
    )


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(1)))
    print("part 2:", part2(read_input_as_string(1)))
