from dataclasses import dataclass
from dataclasses import field


@dataclass
class Operation:
    operation: str
    operands: tuple=tuple()

    def __post_init__(self):
        if self.operation in ('oct', 'bksp'):
            return

        if self.operation.isdigit():
            self.operands = (int(self.operation),)
            self.operation = 'number'

            return

        if self.operation[0] in ('*', '/'):
            self.operands = (int(self.operation[1]),)
            self.operation = self.operation[0]

            return

        # Arrow case '1->9'
        self.operands = (int(self.operation[0]), int(self.operation[3]))
        self.operation = 'replace'

    def __repr__(self):
        return '[{self.operation}{self.operands}]'

    def __hash__(self):
        return hash(self.operation)

    def apply(self, state):
        ops = {
            'number': self._number,
            '*': self._mult,
            '/': self._div,
            'oct': self._oct,
            'bksp': self._bksp,
            'replace': self._replace
        }

        return ops[self.operation](state)

    def _mult(self, state):
        return state * self.operands[0]

    def _div(self, state):
        return state // self.operands[0]

    def _replace(self, state):
        state_str = str(state).replace(str(self.operands[0]), str(self.operands[1]))
        return int(state_str)

    def _number(self, state):
        state_str = str(state) + str(self.operands[0])
        return int(state_str)

    def _bksp(self, state):
        state_str = str(state)[:-1]

        if state_str:
            return int(state_str)

        return 0

    def _oct(self, state):
        return int(oct(state)[2:])


with open('input.txt') as f:
    data = f.read().strip().replace('[', '').replace(']', '').split(' ')

buttons = tuple(Operation(d) for d in data)

queue = [0]
values_generated = set()

for n in queue:
    if n in values_generated or n >= 10_000:
        continue

    for b in buttons:
        new_state = b.apply(n)

        queue.append(new_state)
        values_generated.add(n)

print(sum(values_generated))
