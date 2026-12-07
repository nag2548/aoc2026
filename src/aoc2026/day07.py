import re

from aoc2026.helpers.file_util import read_input_as_string

WITH_COORDINATES = r"(\w+) is at (-?\d+),(-?\d+)"
AWAY_FROM = r"(\w+) is \+?(-?\d+),\+?(-?\d+) from (\w+)"
IS_BETWEEN = r"(\w+) is between (\w+) and (\w+)"


def resolve_coordinates(
    node: str, line_map: dict[str, str]
) -> tuple[float, float] | None:
    instruction = line_map[node]
    if m := re.match(WITH_COORDINATES, instruction):
        return int(m.group(2)), int(m.group(3))
    if m := re.match(AWAY_FROM, instruction):
        other_coord = resolve_coordinates(m.group(4), line_map)
        diff = int(m.group(2)), int(m.group(3))
        if other_coord:
            return other_coord[0] + diff[0], other_coord[1] + diff[1]
    if m := re.match(IS_BETWEEN, instruction):
        a = resolve_coordinates(m.group(2), line_map)
        b = resolve_coordinates(m.group(3), line_map)
        if a and b:
            return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    return None


def part1(input_data: str) -> tuple[float, float] | None:
    line_map = {line.split(" ")[0]: line for line in input_data.splitlines()}
    start = "SHOVEL"
    return resolve_coordinates(start, line_map)


def part2(input_data: str) -> tuple[float, float] | None:
    line_map = {line.split(" ")[0]: line for line in input_data.splitlines()}
    start = "X"
    return resolve_coordinates(start, line_map)


if __name__ == "__main__":
    # print("part 1:", part1(read_input_as_string(7)))
    print("part 2:", part2(read_input_as_string(7)))
