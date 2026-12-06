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

    unique_numbers = {"0"}
    for _ in range(3):
        for n in unique_numbers.copy():
            for operator, btn in buttons:
                unique_numbers.add(operations[operator](n, btn))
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
    new_numbers: set[str] = set()
    while not new_numbers or not new_numbers.issubset(unique_numbers):
        unique_numbers |= new_numbers
        for n in unique_numbers.copy():
            for operator, btn in buttons:
                result = operations[operator](n, btn)
                if len(result) <= 4:
                    new_numbers.add(result)
    return sum(map(int, unique_numbers))


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(5)))
    print("part 2:", part2(read_input_as_string(5)))
