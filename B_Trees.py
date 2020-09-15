#implement a B-tree of minimum degree t. Each non-root node holds
#between t-1 and 2t-1 keys; children counts are one more than that.
#Insert uses the proactive-split strategy: any full node found on
#the way down is split before descending. Search and insert below;
#delete is omitted (~50 more lines of casework).


class BTreeNode:
    def __init__(self, leaf: bool = True):
        self.keys: list = []
        self.children: list = []
        self.leaf = leaf


class BTree:

    def __init__(self, t: int = 3):
        self.t = t
        self.root = BTreeNode(leaf=True)

    def search(self, k, node: BTreeNode | None = None):
        node = node or self.root
        i = 0
        while i < len(node.keys) and k > node.keys[i]:
            i += 1
        if i < len(node.keys) and k == node.keys[i]:
            return (node, i)
        if node.leaf:
            return None
        return self.search(k, node.children[i])

    def insert(self, k) -> None:
        r = self.root
        if len(r.keys) == 2 * self.t - 1:
            new = BTreeNode(leaf=False)
            new.children.append(r)
            self._split_child(new, 0)
            self.root = new
            self._insert_nonfull(new, k)
        else:
            self._insert_nonfull(r, k)

    def _split_child(self, parent: BTreeNode, i: int) -> None:
        t = self.t
        y = parent.children[i]
        z = BTreeNode(leaf=y.leaf)
        z.keys = y.keys[t:]
        if not y.leaf:
            z.children = y.children[t:]
        median = y.keys[t - 1]
        y.keys = y.keys[: t - 1]
        if not y.leaf:
            y.children = y.children[:t]
        parent.children.insert(i + 1, z)
        parent.keys.insert(i, median)

    def _insert_nonfull(self, x: BTreeNode, k) -> None:
        i = len(x.keys) - 1
        if x.leaf:
            x.keys.append(None)
            while i >= 0 and k < x.keys[i]:
                x.keys[i + 1] = x.keys[i]
                i -= 1
            x.keys[i + 1] = k
        else:
            while i >= 0 and k < x.keys[i]:
                i -= 1
            i += 1
            if len(x.children[i].keys) == 2 * self.t - 1:
                self._split_child(x, i)
                if k > x.keys[i]:
                    i += 1
            self._insert_nonfull(x.children[i], k)

    def in_order(self, node: BTreeNode | None = None, out: list | None = None) -> list:
        if out is None:
            out = []
        node = node or self.root
        for i, k in enumerate(node.keys):
            if not node.leaf:
                self.in_order(node.children[i], out)
            out.append(k)
        if not node.leaf:
            self.in_order(node.children[len(node.keys)], out)
        return out


if __name__ == "__main__":
    t = BTree(t=3)  # min degree 3 → up to 5 keys per node
    for v in [10, 20, 5, 6, 12, 30, 7, 17, 50, 80, 1, 2, 3, 4]:
        t.insert(v)
    print("sorted    :", t.in_order())
    print("search 17 :", t.search(17) is not None)
    print("search 99 :", t.search(99) is not None)
