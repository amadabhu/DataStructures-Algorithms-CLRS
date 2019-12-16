#implement disjoint-set forest: each set is a rooted tree, the root
#is the representative. Union-by-rank attaches the shorter tree under
#the taller; find applies path compression so subsequent finds are
#flat. With both heuristics, m operations on n elements run in
#O(m * α(n)) — effectively constant per operation.


class DSF:

    def __init__(self):
        self.parent: dict = {}
        self.rank: dict = {}

    def make_set(self, x) -> None:
        if x in self.parent:
            return
        self.parent[x] = x
        self.rank[x] = 0

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, a, b) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


if __name__ == "__main__":
    ds = DSF()
    for v in "abcdefgh":
        ds.make_set(v)
    for a, b in [("a", "b"), ("c", "d"), ("e", "f"), ("a", "c"), ("e", "g")]:
        ds.union(a, b)
    for v in "abcdefgh":
        print(f"  rep({v}) = {ds.find(v)}")
