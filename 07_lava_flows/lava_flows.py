import re
import time

import numpy as np

begin = time.time()

###

CoefficientMatrix = list[list[float]]


def create_equations(
    descriptions: list[str], symbols: list[str]
) -> tuple[CoefficientMatrix, list[complex]]:
    index_by_symbol = {s: idx for idx, s in enumerate(symbols)}
    matrix = [[0.0 for _ in symbols] for _ in descriptions]
    dependent_vars = []
    for idx, d in enumerate(descriptions):
        symbol, *_ = d.split()
        s_idx = index_by_symbol[symbol]
        if "at" in d:
            matrix[idx][s_idx] = 1
            x, y = [int(n) for n in re.findall(r"\-?\d+", d)]
            dependent_vars.append(complex(x, y))
        elif "from" in d:
            *_, reference = d.split()
            r_idx = index_by_symbol[reference]
            dx, dy = [int(n) for n in re.findall(r"\-?\d+", d)]
            matrix[idx][s_idx] = 1
            matrix[idx][r_idx] = -1
            dependent_vars.append(complex(dx, dy))
        elif "between" in d:
            (*_, a, _, b) = d.split()
            a_idx = index_by_symbol[a]
            b_idx = index_by_symbol[b]
            matrix[idx][s_idx] = 1
            matrix[idx][a_idx] = -0.5
            matrix[idx][b_idx] = -0.5
            dependent_vars.append(complex(0, 0))
    return matrix, dependent_vars


def to_output_string(solution: complex) -> str:
    return f"{round(solution.real)},{round(solution.imag)}"


def resolve(descriptions: list[str]) -> dict[str, complex]:
    location_names = sorted(set(re.findall(r"[A-Z]+", " ".join(descriptions))))
    matrix, dependent_vars = create_equations(descriptions, location_names)
    solution = np.linalg.lstsq(np.array(matrix), np.array(dependent_vars))
    return {name: position for name, position in zip(location_names, solution[0])}


with open("input.txt") as file:
    inp = [line.strip() for line in file]

locations_by_name = resolve(inp)

print(f"Part 1: {to_output_string(locations_by_name['SHOVEL'])}")
print(f"Part 2: {to_output_string(locations_by_name['X'])}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
