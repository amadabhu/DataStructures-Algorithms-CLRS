#implement Floyd-Warshall: O(V^3) all-pairs shortest paths via
#dynamic programming over intermediate vertices. Supports negative
#edge weights but not negative cycles. dp[k][i][j] = shortest path
#from i to j using only vertices 0..k as intermediates.

INF = float("inf")


def floyd_warshall(weights: list) -> list:
    """weights: V x V adjacency matrix; INF where no edge exists."""
    V = len(weights)
    dist = [row[:] for row in weights]
    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


if __name__ == "__main__":
    # 4-vertex graph; rows/cols indexed 0..3
    w = [
        [0,    3,   INF, 7],
        [8,    0,   2,   INF],
        [5,    INF, 0,   1],
        [2,    INF, INF, 0],
    ]
    out = floyd_warshall(w)
    print("shortest distances (rows = source, cols = target):")
    for row in out:
        print(" ", row)
