from aoc2026.helpers.file_util import read_input_as_string


def part1(input_data: str) -> str:
    splits = [line.split(":")[1].strip() for line in input_data.splitlines()]
    seed, start, length = splits[0], int(splits[1]), int(splits[2])

    indices = [x for x, _ in enumerate(seed)]
    k = 0
    while (k * (k + 1)) / 2 + len(seed) < start - 1 + length:
        new_idx = list(range(k, 2 * k + 1))[::-1]
        indices.extend(new_idx)
        k += 1

    password_indices = indices[start - 1 : start - 1 + length]
    password = ""
    for i in password_indices:
        c = i
        while c >= len(seed):
            c = indices[c]
        password += seed[c]

    return password


if __name__ == "__main__":
    print(part1(read_input_as_string(8)))
