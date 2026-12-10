from enum import Enum
from itertools import combinations

from aoc2026.helpers.file_util import read_input_as_string


class Direction(Enum):
    UP = (0, -1)
    RIGHT = (1, 0)
    DOWN = (0, 1)
    LEFT = (-1, 0)

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def shift(self, x, y):
        return x + self.x, y + self.y


print_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

period = {"."}
ups = {"F", "7", "|"}
rights = {"7", "J", "-"}
downs = {"L", "J", "|"}
lefts = {"F", "L", "-"}


def are_compatible(a, b, neighbors: dict[Direction, str]) -> str | None:
    # pylint: disable=too-many-boolean-expressions,too-many-return-statements
    up, right, down, left = (
        neighbors.get(Direction.UP),
        neighbors.get(Direction.RIGHT),
        neighbors.get(Direction.DOWN),
        neighbors.get(Direction.LEFT),
    )
    if (
        a[0] is Direction.UP
        and b[0] is Direction.RIGHT
        and a[1] in period | ups
        and b[1] in period | rights
        and left not in lefts
        and down not in {"|", "L", "J"}
    ):
        return "L"
    if (
        a[0] is Direction.UP
        and b[0] is Direction.DOWN
        and a[1] in period | ups
        and b[1] in period | downs
        and left not in lefts
        and right not in rights
    ):
        return "|"
    if (
        a[0] is Direction.UP
        and b[0] is Direction.LEFT
        and a[1] in period | ups
        and b[1] in period | lefts
        and right not in rights
        and down not in downs
    ):
        return "J"
    if (
        a[0] is Direction.RIGHT
        and b[0] is Direction.LEFT
        and a[1] in period | rights
        and b[1] in period | lefts
        and up not in ups
        and down not in downs
    ):
        return "-"
    if (
        a[0] is Direction.RIGHT
        and b[0] is Direction.DOWN
        and a[1] in period | rights
        and b[1] in period | downs
        and up not in ups
        and left not in lefts
    ):
        return "F"
    if (
        a[0] is Direction.DOWN
        and b[0] is Direction.LEFT
        and a[1] in period | downs
        and b[1] in period | lefts
        and up not in ups
        and right not in rights
    ):
        return "7"

    return None


def grid_to_string(grid):
    max_x = max(x for x, _ in grid)
    max_y = max(y for _, y in grid)
    return "\n".join(
        "".join(grid.get((x, y)) for x in range(max_x + 1)) for y in range(max_y + 1)
    )


def part1(input_data: str) -> tuple[str, int]:
    fields = {
        (x, y): f
        for y, line in enumerate(input_data.splitlines())
        for x, f in enumerate(line)
    }

    replaced = -1
    while replaced != 0:
        replaced = 0
        for p, f in fields.items():
            if f == ".":
                neighbors = {
                    d: fields[d.shift(*p)]
                    for d in Direction
                    if d.shift(*p) in fields and fields[d.shift(*p)] != "#"
                }
                if len(neighbors) < 2:
                    continue

                replacements = set()
                for a, b in combinations(neighbors.items(), 2):
                    replacement = are_compatible(a, b, neighbors)
                    if replacement:
                        replacements.add(replacement)
                if len(replacements) == 1:
                    fields[p] = next(iter(replacements))
                    replaced += 1

    print_time = sum(
        (1 + p[1] + p[0] * 1000) * print_times[f]
        for p, f in fields.items()
        if f not in {".", "#"}
    )
    new_fields = grid_to_string(fields)
    return new_fields, print_time


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(9)))
