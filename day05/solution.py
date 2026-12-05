import itertools
from collections import deque

data = []

with open('input.txt', 'r', encoding='utf-8') as f:
    data = f.readline().strip().replace('[', '').replace(']', '').split(" ")

def parse(input_inst: tuple[str] | str, start: int = 0, max_value: int = float('inf')):
    value: int = start

    if isinstance(input_inst, str):
        input_inst = [input_inst]
    for inst in input_inst:
        new: int = value
        if inst.isnumeric():
            if new != 0:
                new = int(str(new) + inst)
            else:
                new = int(inst)
        elif '*' in inst:
            new = int(new * int(inst[1:]))
        elif '/' in inst:
            new = int(new / int(inst[1:]))
        elif inst == 'bksp':
            new = new // 10
        elif inst == 'oct':
            new = int(format(new, 'o'))
        elif '->' in inst:
            a,b = inst.split('->')
            new = int(str(new).replace(a, b))
        value = new if new <= max_value else value
    return value

# PART 2

data_out = set()
for _ in range(1, 4):
    for x in itertools.product(data, repeat=_):
        data_out.add(parse(x))

print("PART 1: ", sum(data_out))

# PART 2

data_out = {0}
queue = deque([0])

while queue:
    value = queue.popleft()
    for inst in data:
        new = parse(inst, value, 9999)
        if new not in data_out:
            data_out.add(new)
            queue.append(new)

print("PART 2: ", sum(data_out))
