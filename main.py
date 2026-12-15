import os

name = os.listdir("/input")[0]
tokens = iter(open("/input/" + name).read().split())
out = open("/output/" + name.replace(".in", ".out"), "w")
for _ in range(int(next(tokens))):
    rows = int(next(tokens))
    cols = int(next(tokens))
    grid = "#".join(next(tokens) for _ in range(rows))
    width = cols + 1
    dist = [-1] * len(grid)
    dist[grid.find("E")] = 0
    queue = [grid.find("E")]
    for node in queue:
        for nxt in (node + 1, node - 1, node + width, node - width):
            if 0 <= nxt < len(grid) and grid[nxt] != "#" and dist[nxt] == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    out.write(str(dist[grid.find("S")]) + "\n")
