program = ""

with open('input.txt', 'r', encoding='utf-8') as f:
    for line in f:
        program = line.strip()

def part_1(program: str):
    code = "roygbv"
    code_cursor = 0
    result = 0
    for i in range(len(program)):
        if code[code_cursor] == program[i]:
            result += 6
        else:
            x = code.index(program[i]) - code_cursor
            if x < 0:
                x = x + 6
            result += x
            code_cursor = (code_cursor + x) % 6
    return result

print("Part 1 :", part_1(program))

# Part 2

rearranged_program = []
for c in "rvbgyo":
    for _ in range(program.count(c)):
        rearranged_program.append(c)

rearranged_program = "".join(rearranged_program)
# =========
print("Part 2 :", part_1(rearranged_program))