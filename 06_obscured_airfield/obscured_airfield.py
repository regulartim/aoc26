import time
from collections import defaultdict
from collections.abc import Generator

begin = time.time()

###

Adjacency = dict[str, set[str]]
Grid = list[list[str]]
Point = tuple[int, int]

KNOWN_COORDINATES = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}


def make_first_row(adjacency: Adjacency) -> list[str]:
    corners = [k for k, v in adjacency.items() if len(v) == 2]
    result = [corners[0], next(iter(adjacency[corners[0]]))]
    while len(adjacency[result[-1]]) > 2:
        (next_id,) = (
            elem
            for elem in adjacency[result[-1]] - set(result)
            if len(adjacency[elem]) < 4
        )
        result.append(next_id)
    return result


def make_grid(adjacency: Adjacency) -> Grid:
    first_row = make_first_row(adjacency)
    grid = [first_row]
    placed = set(first_row)

    while len(placed) < len(adjacency):
        # current row finished
        if len(grid[-1]) == len(first_row):
            (row_start,) = adjacency[grid[-1][0]] - placed
            grid.append([row_start])
            placed.add(row_start)
        # horizontal position of the next ID to append
        x_pos = len(grid[-1])
        # the single ID that is adjacent to the IDs left and above it, but not yet placed
        (next_id,) = (adjacency[grid[-1][-1]] & adjacency[grid[-2][x_pos]]) - placed
        grid[-1].append(next_id)
        placed.add(next_id)
    return grid


def grid_permutations(grid: Grid) -> Generator[Grid]:
    for _ in range(4):
        flipped = grid[::-1]
        yield flipped
        grid = [list(row) for row in zip(*flipped)]
        yield grid


def light_positions(grid: Grid) -> dict[str, Point]:
    return {
        light_id: (x, y) for y, row in enumerate(grid) for x, light_id in enumerate(row)
    }


def coord_delta(grid: Grid, positions: dict[str, Point]) -> Point | None:
    deltas = set()
    for light_id, (px, py) in KNOWN_COORDINATES.items():
        x, y = positions[light_id]
        deltas.add((px - x, py - y))
    return deltas.pop() if len(deltas) == 1 else None


def get_coords(grid: Grid, light_id: str) -> Point:
    for perm in grid_permutations(grid):
        positions = light_positions(perm)
        delta = coord_delta(perm, positions)
        if delta is not None:
            x, y = positions[light_id]
            dx, dy = delta
            return x + dx, y + dy
    raise ValueError


light_connections = defaultdict(set)
with open("input.txt") as file:
    for line in file:
        light, others = line.strip().split("-")
        for other in others.split(","):
            light_connections[light].add(other)
            light_connections[other].add(light)

light_grid = make_grid(light_connections)
middle = len(light_grid) // 2

print(f"Part 1: {light_grid[middle][middle]}")
print(f"Part 2: {get_coords(light_grid, '2026')}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
