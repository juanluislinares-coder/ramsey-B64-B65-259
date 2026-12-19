#!/usr/bin/env python3
"""Independent checker for the witness of R(B_64, B_65) >= 259 (hence = 259).

No dependencies. Usage:  python3 verify.py [witness.json] [red_graph.g6]

It builds the red graph on 258 vertices from the two sets A and B in witness.json,
then, for EVERY one of the 33,153 vertex pairs, counts the common neighbours of the
same colour (red = edge, blue = non-edge). The book B_k is k triangles sharing an edge,
so "no red B_64" means every red edge has at most 63 common red neighbours, and
"no blue B_65" means every blue edge has at most 64 common blue neighbours.
If red_graph.g6 is present it is decoded separately and must equal the graph built from A and B.
"""
import json, os, sys

def build(m, A, B):
    A, B = set(A), set(B)
    N = 2 * m
    adj = [set() for _ in range(N)]
    for x in range(m):
        for y in range(m):
            d = (y - x) % m
            if d == 0:
                pass
            elif d in A:
                adj[x].add(y)                 # block 0: Cayley graph of A
            else:
                adj[m + x].add(m + y)         # block 1: Cayley graph of the complement of A
            if d in B:
                adj[x].add(m + y); adj[m + y].add(x)   # between blocks: y - x in B
    return adj

def read_g6(path):
    s = open(path).read().strip().encode()
    assert s[0] == 126 and s[1] != 126, 'expected the 4-byte size header of graph6'
    n = ((s[1] - 63) << 12) | ((s[2] - 63) << 6) | (s[3] - 63)
    bits = []
    for c in s[4:]:
        v = c - 63
        assert 0 <= v < 64
        bits.extend((v >> k) & 1 for k in range(5, -1, -1))
    adj = [set() for _ in range(n)]
    p = 0
    for j in range(1, n):
        for i in range(j):
            if bits[p]:
                adj[i].add(j); adj[j].add(i)
            p += 1
    assert not any(bits[p:]), 'non-zero padding'
    return adj

def check(adj):
    N = len(adj)
    assert all(v not in adj[v] for v in range(N)) and all(u in adj[v] for u in range(N) for v in adj[u])
    non = [set(range(N)) - adj[v] - {v} for v in range(N)]
    red = blue = max_red = max_blue = 0
    for u in range(N):
        for v in range(u + 1, N):
            if v in adj[u]:
                red += 1; max_red = max(max_red, len(adj[u] & adj[v]))
            else:
                blue += 1; max_blue = max(max_blue, len(non[u] & non[v]))
    return red, blue, max_red, max_blue, sorted({len(a) for a in adj}), sorted({len(a) for a in non})

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'witness.json')
    gpath = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, 'red_graph.g6')
    w = json.load(open(jpath))
    m, A, B = w['m'], w['A'], w['B']
    assert m == 129 and len(A) == len(set(A)) == 64 and len(B) == len(set(B)) == 64
    assert all(1 <= a < m for a in A) and all(0 <= b < m for b in B)
    assert all((m - a) % m in set(A) for a in A), 'A must be symmetric'
    adj = build(m, A, B)
    red, blue, max_red, max_blue, dr, db = check(adj)
    N = len(adj)
    print('vertices', N, '| pairs', red + blue, '(= %d)' % (N * (N - 1) // 2), '| red edges', red, '| blue edges', blue)
    print('red degrees', dr, '| blue degrees', db)
    print('largest red book : B_%d  (must be at most B_63)' % max_red)
    print('largest blue book: B_%d  (must be at most B_64)' % max_blue)
    ok = red + blue == N * (N - 1) // 2 == 33153 and max_red <= 63 and max_blue <= 64
    if os.path.exists(gpath):
        same = read_g6(gpath) == adj
        print('red_graph.g6 equals the graph built from A and B:', same)
        ok = ok and same
    print('RESULT:', 'VALID - this 2-colouring of K_258 has no red B_64 and no blue B_65, so R(B_64, B_65) >= 259' if ok else 'INVALID')
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
