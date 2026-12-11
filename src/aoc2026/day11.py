import re

from aoc2026.helpers.file_util import read_input_as_string


def part1(input_data: str) -> int:
    lines = list(input_data.splitlines())

    acc = 2026
    for line in lines:
        line = line[len("acc = ") :]
        splits = line.split(" if ")
        if len(splits) < 2 or (
            acc > int(re.findall(r"[+-]?\d+", splits[1])[0])
            if ">" in splits[1]
            else acc < int(re.findall(r"[+-]?\d+", splits[1])[0])
        ):
            number = int(re.findall(r"[+-]?\d+", splits[0])[0])
            if "acc +" in splits[0]:
                acc += number
            else:
                acc = number - acc

    return acc


if __name__ == "__main__":
    print(part1(read_input_as_string(11)))
