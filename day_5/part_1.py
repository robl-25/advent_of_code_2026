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


def binary_bag(buttons, available_buttons, length):
    if length == 3:
        s = 0
        for b in buttons:
            s = b.apply(s)

        return {s}

    all_results = (binary_bag(buttons + [b], available_buttons, length + 1) for b in available_buttons)

    return set().union(*all_results)


with open('input.txt') as f:
    data = f.read().strip().replace('[', '').replace(']', '').split(' ')

buttons = [Operation(d) for d in data]
print(sum(binary_bag([], buttons, 0)))
