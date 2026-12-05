from itertools import chain, product

from aoc2026.helpers.file_util import read_input_as_string

operations = {
    "+": lambda prev, btn: prev + btn if prev != "0" else btn,
    "*": lambda prev, btn: str(int(prev) * int(btn.replace("*", ""))),
    "/": lambda prev, btn: str(int(prev) // int(btn.replace("/", ""))),
    "->": lambda prev, btn: prev.replace(btn.split("->")[0], btn.split("->")[1]),
    "oct": lambda prev, _: oct(int(prev))[2:],
    "bksp": lambda prev, _: prev[: len(prev) - 1] if len(prev) > 1 else "0",
}


def part1(input_data: str) -> int:
    buttons = [
        (next((key for key in operations if key in btn), "+"), btn)
        for btn in [
            btn_str.replace("[", "").replace("]", "")
            for btn_str in input_data.strip().split(" ")
        ]
    ]
    button_groups = list(
        chain(
            product(buttons, repeat=1),
            product(buttons, repeat=2),
            product(buttons, repeat=3),
        )
    )

    unique_numbers = set()
    for button_group in button_groups:
        prev = "0"
        for operator, btn in button_group:
            prev = operations[operator](prev, btn)
        unique_numbers.add(prev)

    return sum(map(int, unique_numbers))


def part2(input_data: str) -> int:
    buttons = [
        (next((key for key in operations if key in btn), "+"), btn)
        for btn in [
            btn_str.replace("[", "").replace("]", "")
            for btn_str in input_data.strip().split(" ")
        ]
    ]

    unique_numbers = {"0"}
    for _ in range(100):
        for n in unique_numbers.copy():
            for operator, btn in buttons:
                result = operations[operator](n, btn)
                if len(result) <= 4:
                    unique_numbers.add(result)
    return sum(map(int, unique_numbers))


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(5)))
    print("part 2:", part2(read_input_as_string(5)))
