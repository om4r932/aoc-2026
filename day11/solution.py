acc = 2026

with open('input.txt', 'r', encoding="utf-8") as f:
    for line in f:
        l = line.strip()
        try:
            exec(l)
        except:
            l += " else acc"
            exec(l)

print(acc)