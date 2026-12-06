from collections import defaultdict, deque

data = defaultdict(set)

with open('input.txt', 'r', encoding='utf-8') as f:
    for line in f:
        node, connections = line.strip().split('-')
        for c in connections.split(','):
            data[node].add(c)
            data[c].add(node)

temp = {k: set(v) for k, v in data.items()}
while len(temp) > 1:
    outer = [n for n, nb in temp.items() if len(nb) < 4]
    if len(outer) == len(temp):
        break
    for n in outer:
        for m in temp[n]:
            if m in temp:
                temp[m].discard(n)
        del temp[n]

print(list(temp)) # PART 1

# ------------------------------------------------

def bfs(data, s):
    d = {s: 0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in data[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)
    return d

def local_coords(d):
    corners = [n for n in d if len(d[n]) == 2]
    A = corners[0]
    dA = bfs(d, A)
    B = min((c for c in corners if c != A), key=lambda c: dA[c])
    dB = bfs(d, B)
    W = dA[B] + 1
    pos = {}
    for n in d:
        y = (dA[n] + dB[n] - (W - 1)) // 2
        pos[n] = (dA[n] - y, y)
    return pos

temp = {k: set(v) for k, v in data.items()}
targets = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
positions = local_coords(temp)

for swap in (False, True):
    for sx in (1, -1):
        for sy in (1, -1):
            def T(p):
                x, y = p[::-1] if swap else p
                return (sx * x, sy * y)
            t1 = T(positions['1'])
            off = (targets['1'][0] - t1[0], targets['1'][1] - t1[1])
            ok = all((T(positions[k])[0] + off[0], T(positions[k])[1] + off[1]) == targets[k] for k in ('2', '3'))
            if ok:
                p = T(positions["2026"])
                print((p[0] + off[0], p[1] + off[1])) # PART 2