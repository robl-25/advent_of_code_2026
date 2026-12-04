from dataclasses import dataclass
from dataclasses import field

from itertools import combinations


@dataclass
class Node:
    symbol: str
    coords: tuple
    matrix: list=field(repr=False)

    def __hash__(self):
        return hash(self.coords)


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

trees = [Node(symbol=s, coords=coords, matrix=matrix) for coords, s in enumerate_n(matrix, n=2) if s == '#']
trees_lookup = {n.coords: n for n in trees}
squares = set()

for a, b in combinations(trees, 2):
    delta_x = abs(b.coords[0] - a.coords[0])
    delta_y = abs(b.coords[1] - a.coords[1])

    if b.coords[0] > a.coords[0]:
        delta_x *= -1

    if b.coords[1] < a.coords[1]:
        delta_y *= -1

    a_next_coords = (
        a.coords[0] + delta_y,
        a.coords[1] + delta_x
    )

    b_next_coords = (
        b.coords[0] + delta_y,
        b.coords[1] + delta_x
    )

    if a_next_coords in trees_lookup and b_next_coords in trees_lookup:
        a_next = trees_lookup[a_next_coords]
        b_next = trees_lookup[b_next_coords]

        squares.add(frozenset([a, b, a_next, b_next]))

print(len(squares))
