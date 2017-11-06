#implement a binary search tree with insert, search, and an in-order
#traversal that returns the sorted sequence of values stored in the tree.


class Node:
    def __init__(self, value: int):
        self.value = value
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None

    def insert(self, value: int) -> None:
        if self.root is None:
            self.root = Node(value)
            return
        cur = self.root
        while True:
            if value < cur.value:
                if cur.left is None:
                    cur.left = Node(value)
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = Node(value)
                    return
                cur = cur.right

    def search(self, value: int) -> bool:
        cur = self.root
        while cur is not None:
            if value == cur.value:
                return True
            cur = cur.left if value < cur.value else cur.right
        return False

    def in_order(self) -> list:
        out = []
        def walk(n):
            if n is None: return
            walk(n.left)
            out.append(n.value)
            walk(n.right)
        walk(self.root)
        return out


if __name__ == "__main__":
    t = BST()
    for v in [5, 1, 9, 3, 7, 2, 8]:
        t.insert(v)
    print("sorted :", t.in_order())
    print("has 7  :", t.search(7))
    print("has 42 :", t.search(42))
