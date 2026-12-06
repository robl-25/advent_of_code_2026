from itertools import cycle
from itertools import zip_longest


def move_prefix(s):
    r = next(((idx, c) for idx, c in enumerate(s) if c != '?'), None)

    if not r:
        return s

    (idx, _) = r
    head, tail = s[:idx], s[idx:]

    return tail + head


def fits(string, command):
    command_l = list(command)

    for idx, a in enumerate(string):
        b = command[idx % len(command)]

        if a != b and '?' not in (a, b):
            return False

        if b == '?' and a != '?':
            command_l[idx % len(command)] = a
            command = ''.join(command_l)

    return True


def incorporate_tail(command, tail):
    new_command = ''

    for a, b in zip_longest(command, tail):
        if a == '?' and b:
            new_command += b
        else:
            new_command += a

    return new_command


def min_command(s):
    s = move_prefix(s)
    chars = set(c for c in s if c != '?')

    if not chars:
        return 1

    command = s[:len(chars)]

    rem = len(s) % len(command)

    if rem > 0:
        _, tail = s[:-rem], s[-rem:]
    else:
        _, tail = s, ''

    command = incorporate_tail(command, tail)

    while not fits(s, command):
        command = s[:len(command) + 1]

        rem = len(s) % len(command)

        if rem > 0:
            tail = s[-rem:]
        else:
            tail = ''

        command = incorporate_tail(command, tail)

    return len(command)


with open('input.txt') as f:
    data = [l.strip() for l in f]

total = 0

for idx, s in enumerate(data):
    total += min_command(s)

print(total)
