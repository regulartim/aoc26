import time

begin = time.time()

###

with open("input.txt") as file:
    trees = {
        (x, y)
        for y, line in enumerate(file)
        for x, char in enumerate(line)
        if char == "#"
    }

edges = ((tree, other) for tree in trees for other in trees)
right_pointing_edges = ((e, f) for e, f in edges if e[0] < f[0] and e[1] <= f[1])

p1_count, p2_count = 0, 0
for (px, py), (qx, qy) in right_pointing_edges:  # highest point and rightmost point
    dx = qx - px
    dy = qy - py

    r = px - dy, py + dx  # leftmost point
    s = qx - dy, qy + dx  # lowest point

    is_square = r in trees and s in trees
    p1_count += is_square and py == qy
    p2_count += is_square


print(f"Part 1: {p1_count}")
print(f"Part 2: {p2_count}")


###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
