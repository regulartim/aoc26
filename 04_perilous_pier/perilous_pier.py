import time
from collections.abc import Generator
from itertools import product

begin = time.time()

###


def is_valid_pattern(barcode: str, pattern: str) -> bool:
    for idx, char in enumerate(barcode):
        other = pattern[idx % len(pattern)]
        if char == "?" or other == "?":
            continue
        if char != other:
            return False
    return True


def fill_pattern(incomplete: str, candidates: set) -> Generator:
    if "?" not in incomplete:
        yield incomplete
        return
    for replacement in product(candidates, repeat=incomplete.count("?")):
        res = incomplete
        for char in replacement:
            res = res.replace("?", char, 1)
        yield res


def find_pattern_length(barcode: str, strict: bool = True) -> int:
    if not barcode.strip("?"):
        return 1
    candidate_chars = set(barcode) - {"?"}
    for pattern_length in range(1, len(barcode)):
        candidates = (
            fill_pattern(barcode[:pattern_length], candidate_chars)
            if strict
            else [barcode[:pattern_length]]
        )
        for pattern in candidates:
            if is_valid_pattern(barcode, pattern):
                return pattern_length
    return len(barcode)


with open("input.txt") as file:
    barcodes = [line.strip() for line in file]

print(f"Part 1: {sum(find_pattern_length(bc) for bc in barcodes)}")
print(f"Part 2: {find_pattern_length(''.join(barcodes).strip('?'), strict=False)}")

###

end = time.time()
runtime_in_ms = round((end - begin) * 1000, 3)
print(f"Runtime: {runtime_in_ms:.3f} ms")
