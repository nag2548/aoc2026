from collections import Counter
from itertools import pairwise

from aoc2026.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    fields = ["r", "o", "y", "g", "b", "v"]
    n = len(fields)
    return sum(
        (fields.index(c) - fields.index(p)) % n or n
        for p, c in pairwise("r" + input_data.strip())
    )


def part2(input_data: str) -> int:
    fields = ["r", "o", "y", "g", "b", "v"]
    n = len(fields)

    fields_ctr = Counter(input_data.strip())
    fields_travelled = 0
    current_field = "r"
    while any(value > 0 for value in fields_ctr.values()):
        for i in range(n, 0, -1):
            desired_field_idx = (fields.index(current_field) + i) % n
            if fields_ctr[fields[desired_field_idx]] > 0:
                fields_travelled += (
                    desired_field_idx - fields.index(current_field)
                ) % n or n
                current_field = fields[desired_field_idx]
                fields_ctr[fields[desired_field_idx]] -= 1
                break

    return fields_travelled


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(2)))
    print("part 2:", part2(read_input_as_string(2)))
