import sys
import heapq


def dijkstra(adj, src):
    V = len(adj)

    # min-heap (priority queue) storing pairs of (distance, node)
    pq = []

    dist = [sys.maxsize] * V

    # distance from source to itself is 0
    dist[src] = 0
    heapq.heappush(pq, (0, src))

    # process the queue until all reachable vertices are finalized
    while pq:
        d, u = heapq.heappop(pq)

        # if this distance not the latest shortest one, skip it
        if d > dist[u]:
            continue

        # explore all neighbors of the current vertex
        for v, w in adj[u]:
            # if we found a shorter path to v through u, update it
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))

    # return the final shortest distances from the source
    return dist

