with open('input.txt') as f:
    commands = [c for c in f.read().strip()]

farm = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

current_pos = 'r'
total = 0

for command in commands:
    if command == current_pos:
        total += len(farm)
    else:
        total += (len(farm) - farm[current_pos] + farm[command]) % len(farm)

    current_pos = command

print(total)
