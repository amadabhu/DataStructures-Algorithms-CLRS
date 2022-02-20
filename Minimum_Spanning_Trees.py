#implement Kruskal's MST: sort edges by weight, then greedily add
#each edge whose endpoints are in different components (tracked
#with a disjoint-set forest). Result is a minimum-weight spanning
#tree. O(E log E) time.


class _DSF:
    def __init__(self): self.p, self.r = {}, {}
    def make(self, x): self.p[x], self.r[x] = x, 0
    def find(self, x):
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]
    def union(self, a, b) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.r[ra] < self.r[rb]:
            ra, rb = rb, ra
        self.p[rb] = ra
        if self.r[ra] == self.r[rb]:
            self.r[ra] += 1
        return True


def kruskal(vertices: list, edges: list) -> list:
    """edges: iterable of (weight, u, v)."""
    ds = _DSF()
    for v in vertices:
        ds.make(v)
    out: list = []
    for w, u, v in sorted(edges):
        if ds.union(u, v):
            out.append((w, u, v))
    return out


if __name__ == "__main__":
    vs = list("abcdef")
    es = [
        (4, "a", "b"), (3, "b", "c"), (4, "a", "c"),
        (2, "c", "d"), (5, "d", "e"), (3, "d", "f"),
        (1, "e", "f"), (4, "b", "d"),
    ]
    mst = kruskal(vs, es)
    print("MST edges (weight, u, v):")
    for e in mst:
        print(" ", e)
    print("total weight:", sum(w for w, _, _ in mst))
