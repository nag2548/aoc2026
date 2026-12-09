import math

from aoc2026.helpers.file_util import read_input_as_string


def part1(input_data: str) -> str:
    splits = [line.split(":")[1].strip() for line in input_data.splitlines()]
    seed, start, length = splits[0], int(splits[1]), int(splits[2])

    password = ""
    password_indices = list(range(start - 1, start - 1 + length))
    for start_index in password_indices:
        p = float(start_index)
        while p >= len(seed):
            k = math.floor(-0.5 + math.sqrt(0.25 - 2 * len(seed) + 2 * p))
            j = p - ((k * (k + 1)) / 2) - len(seed)
            p = 2 * k - j
        password += seed[int(p)]

    return password


def part2(input_data: str) -> str:
    splits = [line.split(":")[1].strip() for line in input_data.splitlines()]
    seed, start, length = splits[0], int(splits[1]) + 100000000000000, int(splits[2])

    password = ""
    password_indices = list(range(start - 1, start - 1 + length))
    for start_index in password_indices:
        p = float(start_index)
        while p >= len(seed):
            k = math.floor(-0.5 + math.sqrt(0.25 - 2 * len(seed) + 2 * p))
            j = p - ((k * (k + 1)) / 2) - len(seed)
            p = 2 * k - j
        password += seed[int(p)]

    return password


if __name__ == "__main__":
    print(part1(read_input_as_string(8)))
    print(part2(read_input_as_string(8)))
