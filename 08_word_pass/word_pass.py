import time
from math import sqrt

begin = time.time()

###

OFFSET = 100_000_000_000_000


def seed_index_of(position: int, seed_length: int) -> int:
    if position < seed_length:
        return position
    # inverted Gauss formula to determine n
    writing_step = int((sqrt(8 * (position - seed_length) + 1) - 1) / 2) + 1
    # first position written by this step
    step_start = seed_length + (writing_step - 1) * writing_step // 2
    position_in_step = position - step_start
    # index of the char that was copied to this position
    copied_from = 2 * (writing_step - 1) - position_in_step
    # follow origin back to the seed
    return seed_index_of(copied_from, seed_length)


def get_password(seed: str, start: int, length: int) -> str:
    password = ""
    for pos in range(start, start + length):
        idx = seed_index_of(pos - 1, len(seed))
        password += seed[idx]
    return password


with open("input.txt") as file:
    lines = list(file)

pw_seed = lines[0].split()[-1]
pw_start = int(lines[1].split()[-1])
pw_length = int(lines[2].split()[-1])

print(f"Part 1: {get_password(pw_seed, pw_start, pw_length)}")
print(f"Part 2: {get_password(pw_seed, pw_start + OFFSET, pw_length)}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
