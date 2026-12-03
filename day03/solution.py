data = []

with open('input.txt', 'r', encoding='utf-8') as f:
    for line in f:
        temp = [c for c in line.strip()]
        data.append(temp)

# Part 1
limit = len(data)
count_part1 = 0

for line in range(limit):
    for row in range(limit):
        if data[line][row] == "#":
            for d in range(1, limit - row):
                if line + d < limit and row + d < limit and data[line][row + d] == "#" and data[line + d][row] == "#" and data[line + d][row + d] == "#":
                    count_part1 += 1


# Part 2
count_part2 = 0
points = {
    (r, c)
    for r, line in enumerate(data)
    for c, char in enumerate(line)
    if char == "#"
}

for line1, row1 in points:
    for line2, row2 in points:
        dist_down = line2 - line1
        dist_right = row2 - row1
        if dist_down >= 0 and dist_right > 0:
            if (line2 - dist_right, row2 + dist_down) in points and (line1 - dist_right, row1 + dist_down) in points:
                count_part2 += 1

print("Total squares (Part 1) :", count_part1)
print("Total squares (Part 2) :", count_part2)