#implement a singly linked list with append, prepend, remove, and a
#traversal that returns the values in order.


class Node:
    def __init__(self, value: int):
        self.value = value
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    def prepend(self, value: int) -> None:
        node = Node(value)
        node.next = self.head
        self.head = node

    def append(self, value: int) -> None:
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = node

    def remove(self, value: int) -> bool:
        prev, cur = None, self.head
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                return True
            prev, cur = cur, cur.next
        return False

    def to_list(self) -> list:
        out, cur = [], self.head
        while cur is not None:
            out.append(cur.value)
            cur = cur.next
        return out


if __name__ == "__main__":
    ll = LinkedList()
    for v in [3, 1, 4, 1, 5, 9, 2, 6]:
        ll.append(v)
    ll.prepend(0)
    print("values   :", ll.to_list())
    print("remove 1 :", ll.remove(1), ll.to_list())
    print("remove 99:", ll.remove(99))
