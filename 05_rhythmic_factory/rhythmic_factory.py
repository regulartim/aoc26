import time
from collections import deque
from collections.abc import Callable

begin = time.time()

###


def factory(button: str) -> Callable:
    if len(button) == 3:  # [A]
        return lambda val: int(str(val) + button[1])
    if "*" in button:  # [*A]
        return lambda val: val * int(button[2])
    if "/" in button:  # [/A]
        return lambda val: val // int(button[2])
    if "->" in button:  # [A->B]
        return lambda val: int(str(val).replace(button[1], button[-2]))
    if button == "[oct]":
        return lambda val: int(oct(val)[2:])
    if button == "[bksp]":
        return lambda val: 0 if val < 10 else int(str(val)[:-1])
    raise ValueError


def reachable_numbers(
    functions: dict[str, Callable], max_button_presses: int | None
) -> set:
    q = deque([([], 0)])
    seen = set()
    while q:
        seq, val = q.popleft()
        if val > 9999:
            continue
        if max_button_presses and len(seq) > max_button_presses:
            continue
        if val in seen:
            continue
        seen.add(val)
        for btn, f in functions.items():
            q.append((seq + [btn], f(val)))
    return seen


with open("input.txt") as file:
    buttons = file.read().split()

button_functions = {btn: factory(btn) for btn in buttons}

print(f"Part 1: {sum(reachable_numbers(button_functions, 3))}")
print(f"Part 2: {sum(reachable_numbers(button_functions, None))}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
