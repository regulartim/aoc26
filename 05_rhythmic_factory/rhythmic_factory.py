import time
from collections import deque
from collections.abc import Callable

begin = time.time()

###


def factory(button: str) -> Callable:
    body = button[1:-1]
    if body.isdigit():  # A
        return lambda val: int(str(val) + body)
    if body.startswith("*"):  # *A
        return lambda val: val * int(body[1:])
    if body.startswith("/"):  # /A
        return lambda val: val // int(body[1:])
    if "->" in body:  # A->B
        a, b = body.split("->")
        return lambda val: int(str(val).replace(a, b))
    if body.startswith("o"):
        return lambda val: int(oct(val)[2:])
    if body.startswith("b"):
        return lambda val: val // 10
    raise ValueError


def reachable_numbers(
    functions: dict[str, Callable], max_button_presses: int | None
) -> set[int]:
    q = deque([(0, 0)])
    seen = {0}
    while q:
        seq, val = q.popleft()
        for f in functions.values():
            res = f(val)
            if res > 9999:
                continue
            if res in seen:
                continue
            seen.add(res)
            if max_button_presses is not None and seq + 1 >= max_button_presses:
                continue
            q.append((seq + 1, res))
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
