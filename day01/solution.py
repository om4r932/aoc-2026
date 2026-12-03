data = {}

with open('./input.txt', 'r', encoding='utf-8') as f:
    for line in f:
        if int(line.strip()) not in data:
            data[int(line.strip())] = 0
        data[int(line.strip())] += 1

sorted_data = sorted(data.items(), key=lambda item: item[1], reverse=True) # Set reverse to False (or remove it) for part 2 results
result = 1
for i in range(3):
    result *= sorted_data[i][0]

print(result)