import time
from itertools import pairwise

begin = time.time()

###

PATTERN = "roygbv"
WAYPOINTS = {color: idx for idx, color in enumerate(PATTERN)}


def total_dist(prog: list[str]) -> int:
    result = 0
    for color_a, color_b in pairwise(prog):
        idx_a, idx_b = WAYPOINTS[color_a], WAYPOINTS[color_b]
        result += idx_b - idx_a
        if idx_a >= idx_b:
            result += len(PATTERN)
    return result


def rearrange(prog: list[str]) -> list[str]:

    def sort_key(color: str) -> int:
        if color == "r":
            return len(PATTERN)
        return WAYPOINTS[color]

    return sorted(prog, key=sort_key, reverse=True)


with open("input.txt") as file:
    program = ["r"] + list(file.read().strip())

print(f"Part 1: {total_dist(program)}")
print(f"Part 2: {total_dist(rearrange(program))}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
