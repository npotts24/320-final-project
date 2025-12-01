import os
import sys

# ensure project root is on sys.path so top-level modules can be imported
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from djikstrasalgorithm import dijkstra

# Adjacency taken from your test file (cleaned into a valid adjacency list)
# Node indices start at 0. I added an empty list at the end for node 15.
adj = [
    [(1, 3), (2, 3)],
    [(3, 1), (3, 2), (3, 4), (3, 6)],
    [(4, 3), (4, 7), (4, 12), (4, 11)],
    [(5, 9)],
    [(6, 3), (6, 8), (6, 9)],
    [(7, 10), (7, 4)],
    [(8, 6), (8, 11)],
    [(9, 5), (9, 6)],
    [(10, 7), (10, 12)],
    [(11, 4), (11, 8), (11, 13)],
    [(12, 4), (12, 10), (12, 14), (12, 15)],
    [(13, 11)],
    [(14, 12)],
    [(15, 12)],
    []  # node 15
]

src = 1

dists = dijkstra(adj, src)

print(f"source = {src}")
for i, d in enumerate(dists):
    if d == sys.maxsize:
        print(f"node {i}: unreachable")
    else:
        print(f"node {i}: {d}")
