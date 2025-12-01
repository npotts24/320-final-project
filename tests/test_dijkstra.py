import sys
from djikstrasalgorithm import dijkstra


def test_large_graph():
    # Node numbers 1–15. Index 0 = node1, index 14 = node15.
    adj = [
        [(1, 3), (2, 3)],                          # node 1
        [(3, 1), (3, 2), (3, 4), (3, 6)],          # node 2
        [(4, 3), (4, 7), (4, 12), (4, 11)],        # node 3
        [(5, 9)],                                  # node 4
        [(6, 3), (6, 8), (6, 9)],                  # node 5
        [(7, 10), (7, 4)],                         # node 6
        [(8, 6), (8, 11)],                         # node 7
        [(9, 5), (9, 6)],                          # node 8
        [(10, 7), (10, 12)],                       # node 9
        [(11, 4), (11, 8), (11, 13)],              # node 10
        [(12, 4), (12, 10), (12, 14), (12, 15)],   # node 11
        [(13, 11)],                                # node 12
        [(14, 12)],                                # node 13
        [(15, 12)],                                # node 14
        []                                         # node 15 (no outgoing edges)
    ]

    # WARNING: We cannot assert expected result until we know your implementation’s output.
    # So for now, run it and print the distances:
    print("Distances from node 1:")
    print(dijkstra(adj, 0))  # node 1 = index 0


def test_unreachable_nodes():
    adj = [
        [],         # node 0
        [(0, 1)]    # node 1
    ]

    assert dijkstra(adj, 0) == [0, sys.maxsize]
    assert dijkstra(adj, 1) == [1, 0]


if __name__ == "__main__":
    test_large_graph()
    test_unreachable_nodes()
