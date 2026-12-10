from collections import deque
from math import prod

from aoc2026.helpers.file_util import read_input_as_string


def get_min_steps(
    start: tuple[int, int], target: tuple[int, int], region: dict[tuple[int, int], str]
) -> int | None:
    moves = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    queue = deque([(start, 0)])
    prev = {start: None}

    while queue:
        node, steps = queue.popleft()
        if node == target:
            return steps

        x, y = node
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if region.get((nx, ny)) in {".", "S"} and (nx, ny) not in prev:
                prev[(nx, ny)] = node
                queue.append(((nx, ny), steps + 1))

    return None


def solve_group(group: str) -> int:
    region = {
        (x, y): col
        for y, row in enumerate(group.splitlines())
        for x, col in enumerate(row)
        if col in {"@", "S", "."}
    }
    robots = [pos for pos, field in region.items() if field == "@"]
    shelters = [pos for pos, field in region.items() if field == "S"]

    return sum(
        get_min_steps(
            robot,
            min(
                (s for s in shelters if s[0] > robot[0]),
                key=lambda s: s[0],
                default=None,
            ),
            region,
        )
        for robot in robots
    )


def part1(input_data: str) -> int:
    groups = list(input_data.split("\n\n"))
    return prod(solve_group(group) for group in groups)


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(10)))
