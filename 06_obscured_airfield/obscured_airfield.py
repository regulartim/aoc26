import time
from collections import defaultdict
from collections.abc import Generator
from math import sqrt

begin = time.time()

###


KNOWN_COORDINATES = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}


def make_grid(adjacency: dict[str, set]) -> list[list]:
    corners = [k for k, v in adjacency.items() if len(v) == 2]
    start_row = [corners[0], next(iter(adjacency[corners[0]]))]
    grid = [start_row]
    placed = set(start_row)

    while len(placed) < len(adjacency):
        # current row empty
        if len(grid[-1]) == 0:
            grid[-1].append(next(p for p in adjacency[grid[-2][0]] - placed))
            placed.add(grid[-1][0])
        is_outer_row = grid[-1][0] in corners
        for candidate in adjacency[grid[-1][-1]]:
            # already placed
            if candidate in placed:
                continue
            # not adjacent to previous row
            if len(adjacency[candidate] - placed) > 2:
                continue
            idx = len(grid[-1])
            match is_outer_row, len(adjacency[candidate]):
                case False, 2:
                    continue
                case (True, 2) | (False, 3):
                    if len(grid) > 1 and candidate not in adjacency[grid[-2][idx]]:
                        continue
                    grid[-1].append(candidate)
                    placed.add(candidate)
                    grid.append([])
                    break
                case (True, 3) | (False, 4):
                    if len(grid) > 1 and candidate not in adjacency[grid[-2][idx]]:
                        continue
                    grid[-1].append(candidate)
                    placed.add(candidate)
                    break
                case True, 4:
                    continue
                case _:
                    raise ValueError
    return grid[:-1]


def grid_permutations(grid: list[list]) -> Generator[list[list]]:
    for _ in range(4):
        flipped = grid[::-1]
        yield flipped
        grid = [list(row) for row in zip(*flipped)]
        yield grid


def find_coords(grid: list[list], light_id: str) -> tuple[int, int]:
    for y, row in enumerate(grid):
        try:
            x = row.index(light_id)
        except ValueError:
            continue
        return (x, y)
    raise ValueError


def coord_delta(grid: list[list]) -> tuple[int, int] | None:
    deltas = set()
    for light_id, (px, py) in KNOWN_COORDINATES.items():
        x, y = find_coords(grid, light_id)
        deltas.add((px - x, py - y))
    return deltas.pop() if len(deltas) == 1 else None


def get_2026_coords(grid: list[list]) -> tuple[int, int]:
    for perm in grid_permutations(grid):
        delta = coord_delta(perm)
        if delta is not None:
            result = find_coords(perm, "2026")
            return (
                result[0] + delta[0],
                result[1] + delta[1],
            )
    raise ValueError


adjacency = defaultdict(set)
with open("input.txt") as file:
    for line in file:
        light, others = line.strip().split("-")
        for other in others.split(","):
            adjacency[light].add(other)
            adjacency[other].add(light)

light_grid = make_grid(adjacency)
middle = int(sqrt(len(adjacency)) // 2)

print(f"Part 1: {light_grid[middle][middle]}")
print(f"Part 2: {get_2026_coords(light_grid)}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
