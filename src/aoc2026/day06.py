from collections import defaultdict, deque

from aoc2026.helpers.file_util import read_input_as_string


def calc_distance(
    start: str, target: str, light_map: dict[str, list[str]]
) -> int | None:
    if start == target:
        return 0
    visited = {start}

    queue = deque([(start, 0)])
    while queue:
        node, dist = queue.popleft()
        for other in light_map[node]:
            if other == target:
                return dist + 1
            if other not in visited:
                visited.add(other)
                queue.append((other, dist + 1))
    return None


def part1(input_data: str) -> int:
    light_map: dict[str, list[str]] = defaultdict(list)
    for line in input_data.splitlines():
        left_id, right = line.split("-")
        right_ids = right.split(",")
        light_map[left_id].extend(right_ids)
        for r in right_ids:
            light_map[r].append(left_id)

    corners = [light_id for light_id, others in light_map.items() if len(others) == 2]
    corner_distances: dict[str, list[int]] = defaultdict(list)
    for light_id in corners:
        for other_id in light_map:
            dist = calc_distance(light_id, other_id, light_map)
            if dist:
                corner_distances[other_id].append(dist)

    return next(
        int(light_id)
        for light_id, dists in corner_distances.items()
        if len(set(dists)) == 1
    )


if __name__ == "__main__":
    print("part 1:", part1(read_input_as_string(6)))
