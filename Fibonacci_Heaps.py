#implement a fibonacci heap supporting insert, find-min, extract-min,
#and decrease-key. Internal structure: a circular doubly-linked root
#list pointing at the min; each tree obeys the heap property; extract
#-min triggers a `consolidate` that merges trees of equal degree;
#decrease-key uses cascading cuts to keep amortized analysis tight.

import math


class FibNode:
    def __init__(self, key):
        self.key = key
        self.degree = 0
        self.parent = None
        self.child = None
        self.mark = False
        self.left = self
        self.right = self


class FibHeap:

    def __init__(self):
        self.min: FibNode | None = None
        self.n = 0

    def _add_to_root(self, x: FibNode) -> None:
        if self.min is None:
            self.min = x
            x.left = x.right = x
        else:
            x.left = self.min
            x.right = self.min.right
            self.min.right.left = x
            self.min.right = x
            if x.key < self.min.key:
                self.min = x

    def insert(self, key) -> FibNode:
        x = FibNode(key)
        self._add_to_root(x)
        self.n += 1
        return x

    def find_min(self):
        return self.min.key if self.min else None

    def extract_min(self):
        z = self.min
        if z is None:
            return None
        if z.child is not None:
            children = []
            c = z.child
            while True:
                children.append(c)
                c = c.right
                if c is z.child:
                    break
            for c in children:
                c.parent = None
                c.left = c.right = c
                self._add_to_root(c)
        z.left.right = z.right
        z.right.left = z.left
        if z is z.right:
            self.min = None
        else:
            self.min = z.right
            self._consolidate()
        self.n -= 1
        return z.key

    def _consolidate(self) -> None:
        max_deg = int(math.log2(self.n)) + 2 if self.n > 0 else 1
        A: list[FibNode | None] = [None] * max_deg
        roots: list[FibNode] = []
        x = self.min
        if x is not None:
            while True:
                roots.append(x)
                x = x.right
                if x is self.min:
                    break
        for w in roots:
            x = w
            d = x.degree
            while d < max_deg and A[d] is not None:
                y = A[d]
                if x.key > y.key:
                    x, y = y, x
                self._link(y, x)
                A[d] = None
                d += 1
            A[d] = x
        self.min = None
        for x in A:
            if x is not None:
                x.left = x.right = x
                if self.min is None:
                    self.min = x
                else:
                    self._add_to_root(x)

    def _link(self, y: FibNode, x: FibNode) -> None:
        y.left.right = y.right
        y.right.left = y.left
        y.parent = x
        if x.child is None:
            x.child = y
            y.left = y.right = y
        else:
            y.left = x.child
            y.right = x.child.right
            x.child.right.left = y
            x.child.right = y
        x.degree += 1
        y.mark = False

    def decrease_key(self, x: FibNode, k) -> None:
        if k > x.key:
            return
        x.key = k
        y = x.parent
        if y is not None and x.key < y.key:
            self._cut(x, y)
            self._cascading_cut(y)
        if x.key < self.min.key:
            self.min = x

    def _cut(self, x: FibNode, y: FibNode) -> None:
        if x.right is x:
            y.child = None
        else:
            x.left.right = x.right
            x.right.left = x.left
            if y.child is x:
                y.child = x.right
        y.degree -= 1
        x.left = x.right = x
        self._add_to_root(x)
        x.parent = None
        x.mark = False

    def _cascading_cut(self, y: FibNode) -> None:
        z = y.parent
        if z is not None:
            if not y.mark:
                y.mark = True
            else:
                self._cut(y, z)
                self._cascading_cut(z)


if __name__ == "__main__":
    h = FibHeap()
    nodes = {v: h.insert(v) for v in [5, 1, 9, 3, 7, 2, 8]}
    print("min:", h.find_min())
    h.decrease_key(nodes[9], 0)  # 9 → 0; should now be the min
    print("after dec-key(9, 0), min:", h.find_min())
    out = []
    while h.n > 0:
        out.append(h.extract_min())
    print("sorted:", out)
