from itertools import count

from aoc2026.helpers.file_util import read_input_as_string


def all_positions_same(line: str, k: int) -> bool:
    parts = [line[i : i + k] for i in range(0, len(line), k)]
    return all(len({p[n] for p in parts if len(p) > n} - {"?"}) <= 1 for n in range(k))


def get_instruction_count(line: str) -> int:
    return next(k for k in count(1) if all_positions_same(line, k))


def part1(input_data: str) -> int:
    return sum(get_instruction_count(line) for line in input_data.splitlines())


def part2(input_data: str) -> int:
    return get_instruction_count(input_data.replace("\n", ""))


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(4)))
    print("part 2:", part2(read_input_as_string(4)))
