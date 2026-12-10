class Queue():
    def __init__(self, *vals):
        self.queue = list(vals)
        
    def pop(self):
        return self.queue.pop(0)
    
    def push(self, value):
        self.queue.append(value)
        
    def length(self):
        return len(self.queue)

    def __len__(self):
        return self.length()

data = []

with open('input.txt', 'r', encoding="utf-8") as f:
    buffer = []
    for line in f:
        l = line.strip()
        if l != "" and l != (''.join(["#" * len(l)])):
            buffer.append(list(l[1:len(l)-1].strip()))
        elif l == "":
            data.append(buffer)
            buffer = []
    data.append(buffer)

def dijkstra(start: tuple[int, int], mapping: list[list[str]]):
    queue = Queue((0, start))
    distances = {(row, col): float('inf') for row in range(len(mapping)) for col in range(len(mapping[row]))}
    distances[start] = 0
    visited = set()
    while len(queue):
        current_distance, current_pos = queue.pop()
        if current_pos in visited:
            continue
        visited.add(current_pos)
        row, col = current_pos
        for (dr, dc) in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            if row + dr >= 0 and row + dr < len(mapping) and col + dc >= 0 and col + dc < len(mapping[row]) and mapping[row][col] != "#" and mapping[row + dr][col + dc] != "#":
                if current_distance + 1 < distances.get((row + dr, col + dc), -1*float("inf")):
                    distances[(row + dr, col + dc)] = current_distance + 1
                    queue.push((current_distance + 1, (row + dr, col + dc)))
            else:
                continue
    return distances


part1 = 1
for idm, m in enumerate(data):
    result = 0
    for idr, robot in enumerate([(x,y) for x in range(len(m)) for y in range(len(m[x])) if m[x][y] == "@"]):
        distances = dijkstra(robot, m)
        for ids, solution in enumerate([(x,y) for x in range(len(m)) for y in range(len(m[x])) if m[x][y] == "S"]):
            print(f"Map n°{idm + 1} with robot {idr + 1} located in {robot} and solution {solution}", end="")
            if distances[solution] != float('inf'):
                print(f"-> {distances[solution]}")
                result += distances[solution]
            else:
                print("")
                pass
    print(f"-----------------\nMap n°{idm + 1} solution : {result}\n-----------------")
    part1 = part1 * result

print("PART 1:", part1)