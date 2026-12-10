import time
from collections import deque
from functools import cache
from heapq import heappop, heappush
from math import prod

begin = time.time()

###

Point = tuple[int, int]


UP, DOWN, LEFT, RIGHT = (0, -1), (0, +1), (-1, 0), (+1, 0)
DIRECTIONS = [UP, DOWN, LEFT, RIGHT]


@cache
def point_add(a: Point, b: Point) -> Point:
    return (a[0] + b[0], a[1] + b[1])


def dists_to_goal(goals: set[Point], walkable: set[Point]) -> dict[Point, int]:
    result = {g: 0 for g in goals}
    q = deque(result)
    while q:
        current = q.popleft()
        for neighbour in (point_add(current, dir) for dir in DIRECTIONS):
            if neighbour in walkable and neighbour not in result:
                result[neighbour] = result[current] + 1
                q.append(neighbour)
    return result


def combined_shortest_path(
    starts: list[Point], walkable: set[Point], distances: dict[Point, int]
) -> int:

    def heuristic(state: tuple[Point, ...]) -> int:
        return max(distances[bot] for bot in state)

    visited = set()
    heap = [(0, 0, tuple(starts))]
    while heap:
        _, dist, state = heappop(heap)
        dist = -dist
        if state in visited:
            continue
        visited.add(state)
        if heuristic(state) == 0:
            return dist
        for dir in DIRECTIONS:
            new_state = []
            for bot in state:
                neighbour = point_add(bot, dir)
                new_state.append(neighbour if neighbour in walkable else bot)
            new_state = tuple(new_state)
            if new_state in visited:
                continue
            new_dist = dist + 1
            heappush(heap, (heuristic(new_state) + new_dist, -new_dist, new_state))
    return -1


path, shelters = set(), set()
robots_by_region = [[]]
with open("input.txt") as file:
    for y, line in enumerate(file):
        if not line.strip():
            robots_by_region.append([])
        for x, char in enumerate(line):
            p = (x, y)
            if char in ".@S":
                path.add(p)
            if char == "@":
                robots_by_region[-1].append(p)
            if char == "S":
                shelters.add(p)

instruction_counts = dists_to_goal(shelters, path)

results = [[], []]
for n, bots in enumerate(robots_by_region):
    results[0].append(sum(instruction_counts[bot] for bot in bots))
    results[1].append(combined_shortest_path(bots, path, instruction_counts))

print(f"Part 1: {prod(results[0])}")
print(f"Part 2: {prod(results[1])}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
