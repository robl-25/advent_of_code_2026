from dataclasses import dataclass
from dataclasses import field

from itertools import combinations


@dataclass
class Node:
    symbol: str
    coords: tuple
    matrix: list=field(repr=False)


def enumerate_n(iterable, start=0, n=1):
    from collections.abc import Iterable

    count = start

    for item in iterable:
        if isinstance(item, Iterable) and n > 1:
            for index, value in enumerate_n(iter(item), start=start, n=n - 1):
                if not isinstance(index, Iterable):
                    index = [index]

                yield tuple([count, *index]), value
        else:
            yield count, item

        count += 1


with open('input.txt') as f:
    matrix = [list(l.strip()) for l in f]

total = 0
trees = [Node(symbol=s, coords=coords, matrix=matrix) for coords, s in enumerate_n(matrix, n=2) if s == '#']

for line_number, _ in enumerate(matrix):
    line = [t for t in trees if t.coords[0] == line_number]

    for a, b in combinations(line, 2):
        delta = max(abs(a.coords[1] - b.coords[1]), 1)

        a_next = next((n for n in trees if n.coords == (a.coords[0] + delta, a.coords[1])), None)
        b_next = next((n for n in trees if n.coords == (b.coords[0] + delta, b.coords[1])), None)

        if a_next and b_next:
            total += 1

print(total)
