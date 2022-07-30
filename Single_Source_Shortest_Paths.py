#implement Dijkstra's single-source shortest paths via a binary heap.
#Assumes non-negative edge weights. Returns {node: shortest distance
#from source}, with `inf` for unreachable nodes. O((V + E) log V).

import heapq


def dijkstra(graph: dict, source) -> dict:
    """graph: {u: [(v, weight), ...]}"""
    dist = {u: float("inf") for u in graph}
    dist[source] = 0
    pq: list = [(0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph.get(u, []):
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist


if __name__ == "__main__":
    g = {
        "a": [("b", 4), ("c", 2)],
        "b": [("c", 5), ("d", 10)],
        "c": [("d", 3)],
        "d": [("e", 4)],
        "e": [],
    }
    d = dijkstra(g, "a")
    for node in sorted(d):
        print(f"  a -> {node}: {d[node]}")
