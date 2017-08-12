#implement a min-heap that supports push, pop, peek, and a one-shot
#"k largest" query using the standard library's heapq.

import heapq


class MinHeap:

    def __init__(self):
        self.data = []

    def push(self, value: int) -> None:
        heapq.heappush(self.data, value)

    def pop(self) -> int:
        if not self.data:
            return -1
        return heapq.heappop(self.data)

    def peek(self) -> int:
        if not self.data:
            return -1
        return self.data[0]

    def k_largest(self, k: int) -> list:
        return heapq.nlargest(k, self.data)


if __name__ == "__main__":
    h = MinHeap()
    for v in [5, 1, 9, 3, 7, 2, 8]:
        h.push(v)
    print("peek:", h.peek())
    print("pop :", h.pop(), h.pop(), h.pop())
    print("top3:", h.k_largest(3))
