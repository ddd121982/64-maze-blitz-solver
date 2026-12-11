"""Fewest steps from S to E per maze: bidirectional breadth-first search.

Both frontiers expand layer by layer and the smaller frontier goes first,
so open mazes settle in roughly half the work of a one-sided search.
Reads /input/<id>.in, writes /output/<id>.out (-1 when unreachable).
"""

import os

WALL = 35


def bfs(g, R, C):
    n = R * C
    s = g.find(b'S')
    e = g.find(b'E')
    ds = [-1] * n
    de = [-1] * n
    ds[s] = 0
    de[e] = 0
    fs = [s]
    fe = [e]
    while fs and fe:
        if len(fs) <= len(fe):
            nf = []
            for u in fs:
                du = ds[u] + 1
                c = u % C
                if u >= C:
                    v = u - C
                    if g[v] != WALL and ds[v] < 0:
                        if de[v] >= 0:
                            return du + de[v]
                        ds[v] = du
                        nf.append(v)
                if u < n - C:
                    v = u + C
                    if g[v] != WALL and ds[v] < 0:
                        if de[v] >= 0:
                            return du + de[v]
                        ds[v] = du
                        nf.append(v)
                if c:
                    v = u - 1
                    if g[v] != WALL and ds[v] < 0:
                        if de[v] >= 0:
                            return du + de[v]
                        ds[v] = du
                        nf.append(v)
                if c < C - 1:
                    v = u + 1
                    if g[v] != WALL and ds[v] < 0:
                        if de[v] >= 0:
                            return du + de[v]
                        ds[v] = du
                        nf.append(v)
            fs = nf
        else:
            nf = []
            for u in fe:
                du = de[u] + 1
                c = u % C
                if u >= C:
                    v = u - C
                    if g[v] != WALL and de[v] < 0:
                        if ds[v] >= 0:
                            return du + ds[v]
                        de[v] = du
                        nf.append(v)
                if u < n - C:
                    v = u + C
                    if g[v] != WALL and de[v] < 0:
                        if ds[v] >= 0:
                            return du + ds[v]
                        de[v] = du
                        nf.append(v)
                if c:
                    v = u - 1
                    if g[v] != WALL and de[v] < 0:
                        if ds[v] >= 0:
                            return du + ds[v]
                        de[v] = du
                        nf.append(v)
                if c < C - 1:
                    v = u + 1
                    if g[v] != WALL and de[v] < 0:
                        if ds[v] >= 0:
                            return du + ds[v]
                        de[v] = du
                        nf.append(v)
            fe = nf
    return -1


def main():
    inp = os.listdir('/input')[0]
    raw = open('/input/' + inp, 'rb').read().split()
    t = int(raw[0])
    p = 1
    out = []
    for _ in range(t):
        R = int(raw[p])
        C = int(raw[p + 1])
        p += 2
        grid = b''.join(raw[p:p + R])
        p += R
        out.append(str(bfs(grid, R, C)))
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + os.path.splitext(inp)[0] + '.out', 'w') as f:
        f.write('\n'.join(out))
        f.write('\n')


main()
