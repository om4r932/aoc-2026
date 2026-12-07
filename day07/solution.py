from z3 import Real, Solver, Or, sat

data = {}
definitions = []

with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        l = line.strip().split(' ')
        item = tuple(map(int, l[-1].split(','))) if 'at' in l else (tuple(map(int, l[2].split(','))), l[-1]) if 'from' in l else (l[-3], l[-1])
        data[l[0]] = item
        definitions.append((l[0], item))

# PART 1

def part1(search):
    coords = data[search]
    if isinstance(coords[0], int) and isinstance(coords[1], int):
        return coords
    elif isinstance(coords[0], tuple):
        node = part1(coords[1])
        return (node[0] + coords[0][0], node[1] + coords[0][1])
    else:
        n1 = part1(coords[0])
        n2 = part1(coords[1])
        return ((n1[0] + n2[0]) // 2, (n1[1] + n2[1]) // 2)


print(part1("SHOVEL"))

# PART 2

points = {}
definitions.append(("SHOVEL", part1("SHOVEL")))

def point(name):
    if name not in points:
        points[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
    return points[name]


s = Solver()

for name, (a, b) in definitions:
    px, py = point(name)
    if isinstance(a, int):
        s.add(px == a, py == b)
    elif isinstance(a, tuple):
        bx, by = point(b)
        s.add(px == bx + a[0], py == by + a[1])
    else:
        ax, ay = point(a)
        bx, by = point(b)
        s.add(px == (ax + bx) / 2, py == (ay + by) / 2)

inconnus = sorted(set(points) - {name for name, _ in definitions})

if s.check() != sat:
    print("Solution not found !")
else:
    m = s.model()
    for name in inconnus:
        x, y = point(name)
        vx = m.eval(x, model_completion=True)
        vy = m.eval(y, model_completion=True)
        print(name, "=", vx, vy)
        
        s.push()
        s.add(Or(x != vx, y != vy))
        if s.check() == sat:
            m2 = s.model()
            print("  pas unique, par exemple :",
                  m2.eval(x, model_completion=True),
                  m2.eval(y, model_completion=True))
        s.pop()
