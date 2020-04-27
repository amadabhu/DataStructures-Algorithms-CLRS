#implement a red-black tree's insert with rebalancing. RBT invariants:
#  1. every node is colored R or B
#  2. the root is B
#  3. red nodes can't have red children
#  4. every root-to-NIL path has the same count of black nodes
#after a standard BST insert (color the new node R), restore the
#invariants via rotations and recoloring. Delete is omitted for
#brevity — it's a separate ~50-line exercise.

RED, BLACK = "R", "B"


class Node:
    def __init__(self, value: int, color=RED):
        self.value = value
        self.color = color
        self.left = None
        self.right = None
        self.parent = None


class RBTree:

    def __init__(self):
        self.NIL = Node(0, BLACK)
        self.root = self.NIL

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        if y.left is not self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _rotate_right(self, x):
        y = x.left
        x.left = y.right
        if y.right is not self.NIL:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x is x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    def insert(self, value: int) -> None:
        new = Node(value)
        new.left = new.right = self.NIL
        # standard BST insert
        parent, cur = None, self.root
        while cur is not self.NIL:
            parent = cur
            cur = cur.left if value < cur.value else cur.right
        new.parent = parent
        if parent is None:
            self.root = new
        elif value < parent.value:
            parent.left = new
        else:
            parent.right = new
        self._fix_insert(new)

    def _fix_insert(self, k):
        while k.parent is not None and k.parent.color == RED:
            gp = k.parent.parent
            if k.parent is gp.left:
                uncle = gp.right
                if uncle.color == RED:                 # case 1: recolor
                    k.parent.color = BLACK
                    uncle.color = BLACK
                    gp.color = RED
                    k = gp
                else:
                    if k is k.parent.right:            # case 2: triangle
                        k = k.parent
                        self._rotate_left(k)
                    k.parent.color = BLACK             # case 3: line
                    gp.color = RED
                    self._rotate_right(gp)
            else:
                uncle = gp.left
                if uncle.color == RED:
                    k.parent.color = BLACK
                    uncle.color = BLACK
                    gp.color = RED
                    k = gp
                else:
                    if k is k.parent.left:
                        k = k.parent
                        self._rotate_right(k)
                    k.parent.color = BLACK
                    gp.color = RED
                    self._rotate_left(gp)
            if k is self.root:
                break
        self.root.color = BLACK

    def in_order(self) -> list:
        out = []
        def walk(n):
            if n is self.NIL:
                return
            walk(n.left)
            out.append((n.value, n.color))
            walk(n.right)
        walk(self.root)
        return out


if __name__ == "__main__":
    t = RBTree()
    for v in [10, 20, 30, 15, 25, 5, 1]:
        t.insert(v)
    print("in-order (value, color):")
    for vc in t.in_order():
        print(" ", vc)
    print("root :", (t.root.value, t.root.color))
