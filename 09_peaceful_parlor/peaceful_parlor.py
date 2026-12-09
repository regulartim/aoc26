import time
from collections.abc import Generator, Iterable

begin = time.time()

###

Point = tuple[int, int]

UP, DOWN, LEFT, RIGHT = (0, -1), (0, +1), (-1, 0), (+1, 0)
DIRECTIONS = [UP, DOWN, LEFT, RIGHT]

ENTERABLE = {
    UP: set(".F7|"),
    DOWN: set(".LJ|"),
    LEFT: set(".FL-"),
    RIGHT: set(".7J-"),
}

CONNECTIONS = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {LEFT, DOWN},
    "L": {UP, RIGHT},
    "J": {LEFT, UP},
}

CHAR_PRINT_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def point_add(a: Point, b: Point) -> Point:
    return (a[0] + b[0], a[1] + b[1])


class Grid:
    def __init__(self, inp: Iterable) -> None:
        self._grid = [list(line.strip()) for line in inp]
        self.height = len(self._grid)
        self.width = len(self._grid[0]) if self._grid else 0

    def __contains__(self, p: Point) -> bool:
        x, y = p
        return 0 <= x < self.width and 0 <= y < self.height

    def __getitem__(self, p: Point) -> str:
        x, y = p
        return self._grid[y][x] if p in self else "#"

    def __setitem__(self, p: Point, char: str) -> None:
        if p not in self:
            raise IndexError
        x, y = p
        self._grid[y][x] = char

    def __iter__(self) -> Generator[tuple[Point, str]]:
        for y, row in enumerate(self._grid):
            for x, char in enumerate(row):
                yield (x, y), char

    def print_time(self) -> int:
        result = 0
        for p, char in self:
            result += CHAR_PRINT_TIME.get(char, 0) * (1 + p[1] + p[0] * 1000)
        return result

    def is_candidate(self, p: Point, char: str) -> bool:
        for direction in DIRECTIONS:
            q = point_add(p, direction)
            if direction in CONNECTIONS[char] and self[q] not in ENTERABLE[direction]:
                return False
            if (
                direction not in CONNECTIONS[char]
                and self[q] in ENTERABLE[direction]
                and self[q] != "."
            ):
                return False
        return True

    def is_in_loop(self, p: Point) -> bool:
        visited = set()
        while p not in visited:
            visited.add(p)
            for neighbour in (point_add(p, d) for d in CONNECTIONS[self[p]]):
                if neighbour in visited:
                    continue
                n_char = self[neighbour]
                if n_char == ".":
                    return False
                p = neighbour
                break
        return True

    def check_candidate(self, char: str, p: Point) -> bool:
        self[p] = char
        result = True
        for neighbour in (point_add(p, d) for d in DIRECTIONS):
            n_char = self[neighbour]
            if n_char != ".":
                continue
            candidates = [
                char for char in CONNECTIONS if self.is_candidate(neighbour, char)
            ]
            if len(candidates) == 1:
                self[neighbour] = candidates[0]
                if self.is_in_loop(p):
                    result = False
                self[neighbour] = "."
        self[p] = "."
        return result

    def fill(self, p2: bool) -> None:
        changed = True
        dots = {p for p, char in self if char == "."}
        while changed:
            placed = set()
            for p in dots:
                candidates = [
                    char for char in CONNECTIONS if self.is_candidate(p, char)
                ]
                if len(candidates) == 1:
                    self[p] = candidates[0]
                    placed.add(p)
                if p2 and len(candidates) == 2:
                    a, b = candidates
                    a_valid = self.check_candidate(a, p)
                    b_valid = self.check_candidate(b, p)
                    if a_valid and not b_valid:
                        self[p] = a
                        placed.add(p)
                    if b_valid and not a_valid:
                        self[p] = b
                        placed.add(p)
            changed = len(placed) > 0
            dots = dots - placed


with open("input.txt") as file:
    mainboard = Grid(file)

mainboard.fill(False)
p1_answer = mainboard.print_time()

mainboard.fill(True)
p2_answer = mainboard.print_time()

print(f"Part 1: {p1_answer}")
print(f"Part 2: {p2_answer}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
