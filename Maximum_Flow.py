#implement Edmonds-Karp: Ford-Fulkerson maximum-flow that uses BFS
#to find each augmenting path, ensuring O(V * E^2) time. Tracks the
#residual graph implicitly via a capacity dict that gets decremented
#along the forward edge and incremented along the reverse edge per
#augmenting path.

from collections import defaultdict, deque


def edmonds_karp(graph: dict, source, sink) -> int:
    """graph: {u: {v: capacity}}; treats edges as directional."""
    cap: dict = defaultdict(lambda: defaultdict(int))
    for u, edges in graph.items():
        for v, c in edges.items():
            cap[u][v] += c
    flow = 0
    while True:
        # BFS for an augmenting path from source to sink
        parent: dict = {source: None}
        q = deque([source])
        while q and sink not in parent:
            u = q.popleft()
            for v, c in cap[u].items():
                if v not in parent and c > 0:
                    parent[v] = u
                    q.append(v)
        if sink not in parent:
            break
        # find the bottleneck along the path
        path = []
        v = sink
        while v != source:
            u = parent[v]
            path.append((u, v))
            v = u
        bottleneck = min(cap[u][v] for u, v in path)
        for u, v in path:
            cap[u][v] -= bottleneck
            cap[v][u] += bottleneck  # reverse residual edge
        flow += bottleneck
    return flow


if __name__ == "__main__":
    g = {
        "s": {"a": 10, "b": 5},
        "a": {"b": 15, "t": 10},
        "b": {"t": 10},
        "t": {},
    }
    print("max flow s -> t:", edmonds_karp(g, "s", "t"))
