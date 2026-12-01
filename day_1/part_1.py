from collections import Counter

with open('input.txt') as f:
    ids = [int(i) for i in f.readlines()]

[(a, _), (b, _), (c, _)] = Counter(ids).most_common(3)

print(a * b * c)
