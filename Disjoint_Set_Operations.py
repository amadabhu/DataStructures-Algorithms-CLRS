#implement disjoint sets using the linked-list representation. Each
#element holds a `rep` pointer to its set's representative; the rep
#also keeps a tail pointer so union can append in O(1) (after the
#O(|smaller|) repointing pass over the absorbed list). This is the
#introductory representation; the forest version is faster.


class DSNode:
    def __init__(self, value):
        self.value = value
        self.rep = self
        self.next: DSNode | None = None
        self.tail: DSNode = self


class DisjointSets:

    def __init__(self):
        self.elements: dict = {}

    def make_set(self, value) -> None:
        if value in self.elements:
            return
        self.elements[value] = DSNode(value)

    def find(self, value):
        return self.elements[value].rep.value

    def union(self, a, b) -> None:
        ra, rb = self.elements[a].rep, self.elements[b].rep
        if ra is rb:
            return
        # walk the absorbed list, repointing every node's rep
        cur = rb
        while cur is not None:
            cur.rep = ra
            cur = cur.next
        ra.tail.next = rb
        ra.tail = rb.tail


if __name__ == "__main__":
    ds = DisjointSets()
    for v in "abcdef":
        ds.make_set(v)
    ds.union("a", "b")
    ds.union("c", "d")
    ds.union("a", "c")
    for v in "abcdef":
        print(f"  rep({v}) = {ds.find(v)}")
