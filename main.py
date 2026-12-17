import os
import sys


def solve_bidir(grid, width, start, goal):
    grid[start] = 1
    grid[goal] = 2
    dist = [0] * len(grid)
    front_a = [start]
    front_b = [goal]
    level_a = 0
    level_b = 0
    best = -1
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            nd = level_a + 1
            for i in front_a:
                j = i - 1
                v = grid[j]
                if v == 46:
                    grid[j] = 1
                    dist[j] = nd
                    append(j)
                elif v == 2:
                    cand = nd + dist[j]
                    if best < 0 or cand < best:
                        best = cand
                j = i + 1
                v = grid[j]
                if v == 46:
                    grid[j] = 1
                    dist[j] = nd
                    append(j)
                elif v == 2:
                    cand = nd + dist[j]
                    if best < 0 or cand < best:
                        best = cand
                j = i - width
                v = grid[j]
                if v == 46:
                    grid[j] = 1
                    dist[j] = nd
                    append(j)
                elif v == 2:
                    cand = nd + dist[j]
                    if best < 0 or cand < best:
                        best = cand
                j = i + width
                v = grid[j]
                if v == 46:
                    grid[j] = 1
                    dist[j] = nd
                    append(j)
                elif v == 2:
                    cand = nd + dist[j]
                    if best < 0 or cand < best:
                        best = cand
            front_a = nxt
            level_a = nd
        else:
            nxt = []
            append = nxt.append
            nd = level_b + 1
            for i in front_b:
                j = i - 1
                v = grid[j]
                if v == 46:
                    grid[j] = 2
                    dist[j] = nd
                    append(j)
                elif v == 1:
                    cand = nd + dist[j]
                    if best < 0 or cand < best:
                        best = cand
                j = i + 1
                v = grid[j]
                if v == 46:
                    grid[j] = 2
                    dist[j] = nd
                    append(j)
                elif v == 1:
                    cand = nd + dist[j]
                    if best < 0 or cand < best:
                        best = cand
                j = i - width
                v = grid[j]
                if v == 46:
                    grid[j] = 2
                    dist[j] = nd
                    append(j)
                elif v == 1:
                    cand = nd + dist[j]
                    if best < 0 or cand < best:
                        best = cand
                j = i + width
                v = grid[j]
                if v == 46:
                    grid[j] = 2
                    dist[j] = nd
                    append(j)
                elif v == 1:
                    cand = nd + dist[j]
                    if best < 0 or cand < best:
                        best = cand
            front_b = nxt
            level_b = nd
        if best >= 0 and level_a + level_b + 1 >= best:
            return best
    return best


def solve_astar(grid, width, cols, start, goal):
    er, ec = divmod(goal, width)
    sr, sc = divmod(start, width)
    grid[goal] = 46
    grid[start] = 3
    dist = [-1] * len(grid)
    dist[start] = 0
    buckets = [None] * (len(grid) + width + cols + 2)
    h0 = abs(sr - er) + abs(sc - ec)
    buckets[h0] = [start]
    f = h0
    hi = h0
    while f <= hi:
        bucket = buckets[f]
        if not bucket:
            f += 1
            continue
        i = bucket.pop()
        if grid[i] == 4:
            continue
        grid[i] = 4
        g = dist[i]
        if i == goal:
            return g
        r, c = divmod(i, width)
        base = r - er
        if base < 0:
            base = -base
        hc = c - ec
        if hc < 0:
            hc = -hc
        ng = g + 1
        j = i + 1
        if grid[j] == 46 and (dist[j] < 0 or ng < dist[j]):
            dist[j] = ng
            nf = ng + base + (hc - 1 if c < ec else hc + 1)
            b = buckets[nf]
            if b is None:
                buckets[nf] = [j]
            else:
                b.append(j)
            if nf > hi:
                hi = nf
        j = i - 1
        if grid[j] == 46 and (dist[j] < 0 or ng < dist[j]):
            dist[j] = ng
            nf = ng + base + (hc - 1 if c > ec else hc + 1)
            b = buckets[nf]
            if b is None:
                buckets[nf] = [j]
            else:
                b.append(j)
            if nf > hi:
                hi = nf
        j = i + width
        if grid[j] == 46 and (dist[j] < 0 or ng < dist[j]):
            dist[j] = ng
            nf = ng + (base - 1 if r < er else base + 1) + hc
            b = buckets[nf]
            if b is None:
                buckets[nf] = [j]
            else:
                b.append(j)
            if nf > hi:
                hi = nf
        j = i - width
        if grid[j] == 46 and (dist[j] < 0 or ng < dist[j]):
            dist[j] = ng
            nf = ng + (base - 1 if r > er else base + 1) + hc
            b = buckets[nf]
            if b is None:
                buckets[nf] = [j]
            else:
                b.append(j)
            if nf > hi:
                hi = nf
    return -1


def solve(block):
    nl = block.find(b"\n")
    cols = nl if nl >= 0 else len(block)
    width = cols + 1
    pad = b"#" * width
    grid = bytearray(pad)
    grid += block
    grid += b"\n"
    grid += pad
    start = grid.index(83)
    goal = grid.index(69)
    if block.count(35) * 20 >= len(block) * 7:
        return solve_bidir(grid, width, start, goal)
    return solve_astar(grid, width, cols, start, goal)


def main():
    in_path = None
    out_path = None
    if os.path.isdir("/input"):
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                in_path = "/input/" + name
                out_path = "/output/" + name[:-3] + ".out"
                break
    if in_path is None:
        data = sys.stdin.buffer.read()
    else:
        with open(in_path, "rb") as fh:
            data = fh.read()
    answers = []
    for block in data.split(b"\n\n"):
        if block.endswith(b"\n"):
            block = block[:-1]
        if block:
            answers.append(str(solve(block)))
    text = "\n".join(answers)
    if text:
        text += "\n"
    if out_path is None:
        sys.stdout.write(text)
    else:
        with open(out_path, "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
