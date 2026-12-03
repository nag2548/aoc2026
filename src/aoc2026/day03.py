from aoc2026.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    max_len = len(input_data.splitlines())
    trees = {
        (x, y)
        for y, line in enumerate(input_data.splitlines())
        for x, c in enumerate(line)
        if c == "#"
    }
    return sum(
        1
        for x, y in trees
        for d in range(1, min(max_len - x, max_len - y))
        if (x + d, y) in trees and (x, y + d) in trees and (x + d, y + d) in trees
    )


def part2(input_data: str) -> int:
    max_len = len(input_data.splitlines())
    trees = {
        (x, y)
        for y, line in enumerate(input_data.splitlines())
        for x, c in enumerate(line)
        if c == "#"
    }
    return sum(
        1
        for x, y in trees
        for d in range(1, min(max_len - x, max_len - y))
        for dd in range(min(x, max_len - y - d - 1) + 1)
        if (
            (x + d, y + dd) in trees
            and (x - dd, y + d) in trees
            and (x + d - dd, y + d + dd) in trees
        )
    )


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(3)))
    print("part 2:", part2(read_input_as_string(3)))
