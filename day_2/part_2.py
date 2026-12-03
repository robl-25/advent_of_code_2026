from collections import Counter

with open('input.txt') as f:
    commands = [c for c in f.read().strip()]

c = Counter(commands)

print(6 * c['r'] + 5 + 6 * (c['v'] - 1) + 5 + 6 * (c['b'] - 1) + 5 + 6 * (c['g'] - 1) + 5 + 6 * (c['y'] - 1) + 5 + 6 * (c['o'] - 1))