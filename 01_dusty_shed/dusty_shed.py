import time
from collections import Counter
from math import prod

begin = time.time()

###

with open("input.txt") as file:
    crates = [int(line) for line in file]

crate_counts = Counter(crates).most_common()

print(f"Part 1: {prod(cid for cid, n in crate_counts[:3])}")
print(f"Part 2: {prod(cid for cid, n in crate_counts[-3:])}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
