#implement a binary search tree with insert, search, in-order traversal,
#and the tricky operation: delete (using the in-order successor when a
#node has two children).


class Node:
    def __init__(self, value: int):
        self.value = value
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None

    def insert(self, value: int) -> None:
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None:
            return Node(value)
        if value < node.value:
            node.left = self._insert(node.left, value)
        else:
            node.right = self._insert(node.right, value)
        return node

    def search(self, value: int) -> bool:
        cur = self.root
        while cur is not None:
            if value == cur.value:
                return True
            cur = cur.left if value < cur.value else cur.right
        return False

    def delete(self, value: int) -> None:
        self.root = self._delete(self.root, value)

    def _delete(self, node, value):
        if node is None:
            return None
        if value < node.value:
            node.left = self._delete(node.left, value)
        elif value > node.value:
            node.right = self._delete(node.right, value)
        else:
            # zero or one child: splice out
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # two children: replace with in-order successor (min of right)
            succ = node.right
            while succ.left is not None:
                succ = succ.left
            node.value = succ.value
            node.right = self._delete(node.right, succ.value)
        return node

    def in_order(self) -> list:
        out = []
        def walk(n):
            if n is None:
                return
            walk(n.left)
            out.append(n.value)
            walk(n.right)
        walk(self.root)
        return out


if __name__ == "__main__":
    t = BST()
    for v in [5, 3, 8, 1, 4, 7, 9]:
        t.insert(v)
    print("sorted        :", t.in_order())
    t.delete(5)  # root with two children — exercises the successor path
    print("after del 5   :", t.in_order())
    t.delete(99)  # missing key — no-op
    print("after del 99  :", t.in_order())
