#implement a van Emde Boas tree on a universe of size u (power of 2).
#vEB gives O(log log u) for member, min, max, successor. Recursive
#structure: each node has sqrt(u) cluster vEB trees plus a `summary`
#vEB tree marking which clusters are non-empty. Insert + member +
#successor shown; delete + predecessor are the same shape.

import math


class VEBTree:

    def __init__(self, u: int):
        self.u = u
        self.min: int | None = None
        self.max: int | None = None
        if u <= 2:
            self.summary = None
            self.cluster = []
        else:
            # universe split: high_u clusters of low_u each, both powers of 2
            half = (int(math.log2(u)) + 1) // 2
            self.high_u = 1 << half
            self.low_u = u // self.high_u
            self.summary = VEBTree(self.high_u)
            self.cluster = [VEBTree(self.low_u) for _ in range(self.high_u)]

    def _high(self, x: int) -> int: return x // self.low_u
    def _low(self, x: int) -> int: return x % self.low_u

    def member(self, x: int) -> bool:
        if x == self.min or x == self.max:
            return True
        if self.u <= 2:
            return False
        return self.cluster[self._high(x)].member(self._low(x))

    def insert(self, x: int) -> None:
        if self.min is None:
            self.min = self.max = x
            return
        if x < self.min:
            x, self.min = self.min, x
        if self.u > 2:
            h, l = self._high(x), self._low(x)
            if self.cluster[h].min is None:
                self.summary.insert(h)
                self.cluster[h].min = self.cluster[h].max = l
            else:
                self.cluster[h].insert(l)
        if self.max is None or x > self.max:
            self.max = x

    def successor(self, x: int) -> int | None:
        if self.u <= 2:
            if x == 0 and self.max == 1:
                return 1
            return None
        if self.min is not None and x < self.min:
            return self.min
        h, l = self._high(x), self._low(x)
        max_low = self.cluster[h].max
        if max_low is not None and l < max_low:
            offset = self.cluster[h].successor(l)
            return h * self.low_u + offset
        succ_cluster = self.summary.successor(h)
        if succ_cluster is None:
            return None
        offset = self.cluster[succ_cluster].min
        return succ_cluster * self.low_u + offset


if __name__ == "__main__":
    t = VEBTree(16)
    for v in [3, 7, 1, 13, 9, 11]:
        t.insert(v)
    print("min          :", t.min)
    print("max          :", t.max)
    print("member(7)    :", t.member(7))
    print("member(5)    :", t.member(5))
    print("successor(7) :", t.successor(7))
    print("successor(11):", t.successor(11))
    print("successor(13):", t.successor(13))
