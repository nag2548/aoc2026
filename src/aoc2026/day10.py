import heapq
from collections import deque
from math import inf, prod

from aoc2026.helpers.file_util import read_input_as_string


def get_min_steps2(
    pairs: dict[tuple[int, int], tuple[int, int]], region: dict[tuple[int, int], str]
) -> int | None:
    moves = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    starts, targets = tuple(pairs.keys()), tuple(pairs.values())

    def h(state):
        return max(abs(p[0] - t[0]) + abs(p[1] - t[1]) for p, t in zip(state, targets))

    heap = [(h(starts), 0, starts)]
    best_g = {starts: 0}

    while heap:
        _, g, state = heapq.heappop(heap)

        if state == targets:
            return g

        if g > best_g.get(state, inf):
            continue

        for dx, dy in moves:
            next_state = tuple(
                (x + dx, y + dy) if (x + dx, y + dy) in region else (x, y)
                for x, y in state
            )
            if next_state == state:
                continue
            if g + 1 < best_g.get(next_state, inf):
                best_g[next_state] = g + 1
                heapq.heappush(heap, (g + 1 + h(next_state), g + 1, next_state))

    return None


def get_min_steps(
    start: tuple[int, int], target: tuple[int, int], region: dict[tuple[int, int], str]
) -> int | None:
    moves = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    queue = deque([(start, 0)])
    prev: dict[tuple[int, int], tuple[int, int] | None] = {start: None}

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


def solve_group2(group: str) -> int | None:
    region = {
        (x, y): col
        for y, row in enumerate(group.splitlines())
        for x, col in enumerate(row)
        if col in {"@", "S", "."}
    }
    robots = [pos for pos, field in region.items() if field == "@"]
    shelters = [pos for pos, field in region.items() if field == "S"]

    pairs = {
        robot: min((s for s in shelters if s[0] > robot[0]), key=lambda s: s[0])
        for robot in robots
    }
    return get_min_steps2(pairs, region)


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
        steps
        for robot in robots
        if (
            steps := get_min_steps(
                robot,
                min(
                    (s for s in shelters if s[0] > robot[0]),
                    key=lambda s: s[0],
                ),
                region,
            )
        )
        is not None
    )


def part1(input_data: str) -> int:
    groups = list(input_data.split("\n\n"))
    return prod(solve_group(group) for group in groups)


def part2(input_data: str) -> int:
    groups = list(input_data.split("\n\n"))
    return prod(steps for group in groups if (steps := solve_group2(group)) is not None)


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(10)))
    print("part 2:", part2(read_input_as_string(10)))
