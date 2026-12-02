from collections import Counter

from aoc2026.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    fields = ["r", "o", "y", "g", "b", "v"]
    n = len(fields)

    fields_travelled = 0
    current_field = "r"
    for c in input_data.strip():
        diff = fields.index(c) - fields.index(current_field)
        fields_travelled += diff if diff > 0 else n + diff
        current_field = c

    return fields_travelled


def part2(input_data: str) -> int:
    fields = ["r", "o", "y", "g", "b", "v"]
    n = len(fields)

    fields_ctr = Counter([*input_data.strip()])
    fields_travelled = 0
    current_field = "r"
    while any(value > 0 for value in fields_ctr.values()):
        for i in range(n, 0, -1):
            desired_field_idx = (fields.index(current_field) + i) % n
            if fields_ctr[fields[desired_field_idx]] > 0:
                diff = desired_field_idx - fields.index(current_field)
                fields_travelled += diff if diff > 0 else n + diff
                current_field = fields[desired_field_idx]
                fields_ctr[fields[desired_field_idx]] -= 1
                break

    return fields_travelled


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(2)))
    print("part 2:", part2(read_input_as_string(2)))
