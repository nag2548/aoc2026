from aoc2026.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    max_x, max_y = len(input_data.splitlines()[0]), len(input_data.splitlines())
    trees = {
        (x, y)
        for y, line in enumerate(input_data.splitlines())
        for x, c in enumerate(line)
        if c == "#"
    }

    square_count = 0
    for x, y in trees:
        for d in range(1, min(max_x - x, max_y - y)):
            if (x + d, y) in trees and (x, y + d) in trees and (x + d, y + d) in trees:
                square_count += 1

    return square_count


def part2(input_data: str) -> int:
    max_x, max_y = len(input_data.splitlines()[0]), len(input_data.splitlines())
    trees = {
        (x, y)
        for y, line in enumerate(input_data.splitlines())
        for x, c in enumerate(line)
        if c == "#"
    }

    square_count = 0
    for x, y in trees:
        for d in range(1, min(max_x - x, max_y - y)):
            for dd in range(max(max_x - x, max_y - y)):
                if (
                    (x + d, y + dd) in trees
                    and (x - dd, y + d) in trees
                    and (x + d - dd, y + d + dd) in trees
                ):
                    square_count += 1

    return square_count


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(3)))
    print("part 2:", part2(read_input_as_string(3)))
