import math
from collections import defaultdict
from fractions import Fraction

from aoc2026.helpers.file_util import read_input_as_string


def build_grid(input_data: str) -> list[list[str]]:
    light_map: dict[str, set[str]] = defaultdict(set)
    for line in input_data.splitlines():
        left_id, right = line.split("-")
        right_ids = right.split(",")
        light_map[left_id].update(right_ids)
        for right_id in right_ids:
            light_map[right_id].add(left_id)

    n = math.isqrt(len(light_map))
    corner = next(
        light_id for light_id, others in light_map.items() if len(others) == 2
    )
    row = [corner]
    while len(row) < n:
        row.append(
            next(
                x for x in light_map[row[-1]] if len(light_map[x]) < 4 and x not in row
            )
        )
    grid = [row]
    for row_index in range(1, n):
        previous_rows = set(grid[-1]) | (set(grid[-2]) if row_index > 1 else set())
        grid.append([next(iter(light_map[p] - previous_rows)) for p in grid[-1]])
    return grid


def part1(input_data: str) -> int:
    grid = build_grid(input_data)
    return int(grid[len(grid) // 2][len(grid) // 2])


def sub(p, q):
    return (p[0] - q[0], p[1] - q[1])


def solve_basis_coeffs(d, b1, b2):
    det = b1[0] * b2[1] - b2[0] * b1[1]
    if det == 0:
        raise ValueError("reference lights are collinear on the grid")
    alpha = Fraction(d[0] * b2[1] - d[1] * b2[0], det)
    beta = Fraction(b1[0] * d[1] - b1[1] * d[0], det)
    return alpha, beta


def place_light(
    positions: dict[str, tuple[int, int]],
    known: dict[str, tuple[int, int]],
    target: str,
):
    (a, ta), (b, tb), (c, tc) = known.items()
    d1, d2 = sub(positions[b], positions[a]), sub(positions[c], positions[a])
    e1, e2 = sub(tb, ta), sub(tc, ta)
    alpha, beta = solve_basis_coeffs(sub(positions[target], positions[a]), d1, d2)
    return (
        int(ta[0] + alpha * e1[0] + beta * e2[0]),
        int(ta[1] + alpha * e1[1] + beta * e2[1]),
    )


def part2(
    input_data: str, target_node_id: str, coordinates: dict[str, tuple[int, int]]
) -> tuple[int, int]:
    grid = build_grid(input_data)
    positions = {p: (x, y) for y, row in enumerate(grid) for x, p in enumerate(row)}
    return place_light(positions, coordinates, target_node_id)


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(6)))
    print(
        "part 2:",
        part2(
            read_input_as_string(6),
            "2026",
            {"1": (47, 30), "2": (29, 59), "3": (56, 35)},
        ),
    )
