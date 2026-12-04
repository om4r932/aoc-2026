codes = []

with open('input.txt', 'r', encoding='utf-8') as f:
    for line in f:
        codes.append(line.strip())

def checkValidLength(code, length):
    test = ["?"] * length
    for i in range(len(code)):
        if code[i] == "?":
            continue
        if test[i % length] == "?":
            test[i % length] = code[i]
        elif test[i % length] != code[i]:
            return False
    return True

part1 = 0
for code in codes:
    for x in range(1, len(code) + 1):
        if checkValidLength(code, x):
            part1 += x
            break

print("PART 1 :", part1)

part2_input = "".join(codes)
for x in range(1, len(part2_input) + 1):
    if checkValidLength(part2_input, x):
        print("PART 2 :", x)
        break