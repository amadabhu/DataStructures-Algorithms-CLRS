# Data Structures & Algorithms — practice

Compact, single-file Python implementations of the data structures and algorithms from CLRS chapters 6–26. Each file is self-contained, uses only the standard library, and runs as a script (`python <file>.py`) to print a small demo.

The table below lists every file by **time complexity per primary operation, in increasing order**. Diagrams for each follow in the same order.

| # | File | Primary op(s) | Time | Space |
|---|---|---|---|---|
| 1 | [Hash_Tables.py](Hash_Tables.py) | `set` / `get` / `delete` | **O(1)** avg, O(n) worst | O(n + m) |
| 2 | [LRU_Cache.py](LRU_Cache.py) | `get` / `put` | **O(1)** | O(capacity) |
| 3 | [Stack_Queue.py](Stack_Queue.py) | stack `push` / `pop` | **O(1)** stack, O(n) queue dequeue | O(n) |
| 4 | [Disjoint_Set_Forests.py](Disjoint_Set_Forests.py) | `find` / `union` | **O(α(n))** ≈ O(1) | O(n) |
| 5 | [Disjoint_Set_Operations.py](Disjoint_Set_Operations.py) | linked-list rep | `find` O(1), `union` O(n) | O(n) |
| 6 | [Linked_List.py](Linked_List.py) | `append` / `remove` | O(n), `prepend` O(1) | O(n) |
| 7 | [Van_Emde_Boas_Trees.py](Van_Emde_Boas_Trees.py) | `insert` / `member` / `successor` | **O(log log u)** | O(u) |
| 8 | [Heap.py](Heap.py) | `push` / `pop` | **O(log n)** | O(n) |
| 9 | [Tree.py](Tree.py) | BST `insert` / `search` | O(h) — **avg O(log n)**, worst O(n) | O(n) |
| 10 | [Binary_Search_Trees.py](Binary_Search_Trees.py) | + `delete` | O(h) | O(n) |
| 11 | [Red_Black_Trees.py](Red_Black_Trees.py) | balanced `insert` | **O(log n)** worst-case | O(n) |
| 12 | [B_Trees.py](B_Trees.py) | `insert` / `search` | **O(log_t n)** | O(n) |
| 13 | [Fibonacci_Heaps.py](Fibonacci_Heaps.py) | `insert` / `decrease-key` O(1) amortized; `extract-min` O(log n) amortized | mixed | O(n) |
| 14 | [Sorting_Linear_Time.py](Sorting_Linear_Time.py) | counting sort | **O(n + k)** | O(n + k) |
| 15 | [Dynamic_Programming.py](Dynamic_Programming.py) | fib (memo) | **O(n)**; LCS **O(m·n)** | O(n) / O(m·n) |
| 16 | [Greedy_Algorithms.py](Greedy_Algorithms.py) | activity selection | **O(n log n)** sort + O(n) scan | O(n) |
| 17 | [Heap_Sort.py](Heap_Sort.py) | sort | **O(n log n)** | O(1) |
| 18 | [Quick_Sort.py](Quick_Sort.py) | sort | avg **O(n log n)**, worst O(n²) | O(log n) |
| 19 | [Bubble_Sort.py](Bubble_Sort.py) | sort | **O(n²)** worst, O(n) best | O(1) |
| 20 | [Minimum_Spanning_Trees.py](Minimum_Spanning_Trees.py) | Kruskal | **O(E log E)** | O(V) |
| 21 | [Single_Source_Shortest_Paths.py](Single_Source_Shortest_Paths.py) | Dijkstra (heap) | **O((V + E) log V)** | O(V) |
| 22 | [All_Pairs_Shortest_Paths.py](All_Pairs_Shortest_Paths.py) | Floyd-Warshall | **O(V³)** | O(V²) |
| 23 | [Maximum_Flow.py](Maximum_Flow.py) | Edmonds-Karp | **O(V·E²)** | O(V + E) |

Notation: `n` = number of elements, `m` = collisions / second sequence length, `k` = value range, `u` = vEB universe, `t` = B-tree minimum degree, `V/E` = graph vertices/edges, `α` = inverse Ackermann.

---

## 1 — Hash_Tables · O(1) avg

Separate chaining: bucket index is `hash(key) % size`; collisions hang off as a list of `(key, value)` pairs.

```
  buckets:
   [0] ─► (apple, 1)
   [1] ─► (banana, 2) ─► (cherry, 3)
   [2] ─►
   [3] ─► (date, 4) ─► (egg, 5) ─► (fig, 6)
   [4] ─►
```

Worst-case O(n) when every key collides into one bucket.

---

## 2 — LRU_Cache · O(1)

Wraps `collections.OrderedDict`. On hit, move the key to the end; once full, evict the front (least recently used).

```
  most-recent ──────────────────────► least-recent
       end                                 front
   ┌────┐  ┌────┐  ┌────┐  ┌────┐
   │ K3 │──│ K1 │──│ K4 │──│ K2 │
   └────┘  └────┘  └────┘  └────┘
                                  ↑ evict on overflow
```

---

## 3 — Stack_Queue · O(1) stack, O(n) FIFO via list

Stack is LIFO via `list.append` / `list.pop`. Queue using `list.pop(0)` is O(n) — use `collections.deque` in real code.

```
  stack (LIFO):           queue (FIFO):
       push ─►                      ◄─ enqueue
        ┌────┐               ┌──┬──┬──┬──┐
        │ 7  │ ◄ top         │a │b │c │d │
        ├────┤               └──┴──┴──┴──┘
        │ 3  │                ▲
        ├────┤                └─ dequeue (pop(0))
        │ 5  │
        └────┘
        ◄ pop
```

---

## 4 — Disjoint_Set_Forests · O(α(n)) ≈ constant

Each set is a tree, root is the rep. **Union by rank** + **path compression** flattens the tree on every `find`, so amortized cost is essentially constant.

```
  before union(b, e):           after, with path compression:
       a       e                      a
       │       │                    ╱ │ ╲
       b       f                   b  c  d
       │                                 │
       c                                (after find(d), d's parent → a)
       │
       d
```

---

## 5 — Disjoint_Set_Operations · linked-list rep

Each element points at its set's representative; rep keeps a tail pointer so `union` is O(|smaller list|) — slower than the forest, simpler to reason about.

```
  set {a, b, c}:        set {d, e}:
   a ─► b ─► c           d ─► e
   ▲    │    │           ▲    │
   │    rep  rep          │    rep
   └────┘    │            └────┘
   └─────────┘
```

`union` walks the absorbed list, repointing every `rep` to the survivor.

---

## 6 — Linked_List · O(n) most ops, O(1) prepend

Singly-linked. Prepend is O(1); append/remove must walk.

```
  head ─► [3] ─► [1] ─► [4] ─► [1] ─► [5] ─► None

  prepend(0):
  head ─► [0] ─► [3] ─► [1] ─► [4] ─► [1] ─► [5] ─► None

  remove(1):  (first match unlinked)
  head ─► [0] ─► [3] ─► [4] ─► [1] ─► [5] ─► None
```

---

## 7 — Van_Emde_Boas_Trees · O(log log u)

Universe of size `u` (power of 2). Each node stores `min`/`max` directly and recurses into `sqrt(u)` cluster vEB trees plus a `summary` vEB marking which clusters are non-empty.

```
  vEB(u=16)
  ├─ min=1, max=13
  ├─ summary = vEB(u=4)        ← which clusters have entries
  └─ cluster[0..3]: each vEB(u=4)
       cluster[0] → {3}        (1 stored as parent.min, not in cluster)
       cluster[1] → {7}
       cluster[2] → {9, 11}
       cluster[3] → {13}
```

`successor(x)` either stays inside the current cluster or jumps to the next non-empty cluster via `summary`.

---

## 8 — Heap (binary, min) · O(log n)

Implicit binary tree in an array. Parent of `i` is `(i-1)//2`; children are `2i+1` and `2i+2`.

```
        [1]
       ╱   ╲
     [3]   [2]
    ╱  ╲   ╱
  [5]  [4][8]

  array:  [1, 3, 2, 5, 4, 8]
  index:   0  1  2  3  4  5

  push(x): place at end, sift up while smaller than parent.
  pop()  : take root, move last to root, sift down.
```

---

## 9 — Tree (BST, basic) · O(h)

Binary search tree, no balancing. `h ≈ log n` on random insertions, but `h = n` if you insert in sorted order (degenerates to a linked list).

```
            [5]
           ╱   ╲
         [3]   [8]
        ╱  ╲     ╲
      [1]  [4]   [9]

  in-order traversal → [1, 3, 4, 5, 8, 9]   (always sorted)
```

---

## 10 — Binary_Search_Trees · O(h) with delete

Same shape as `Tree.py`, plus the **delete with two children** case: replace the node's value with its **in-order successor** (smallest in the right subtree), then delete that successor.

```
   delete(5) from above:

           [5]                       [8]
          ╱   ╲      successor(5)   ╱   ╲
        [3]   [8]    is 8 (min of  [3]   [9]
       ╱  ╲     ╲    right subtree) ╱  ╲
     [1]  [4]   [9]                [1]  [4]
```

---

## 11 — Red_Black_Trees · O(log n) worst case

A BST where every node is colored R or B and the four invariants force `h ≤ 2·log₂(n+1)`. Insert places a red node, then fixes violations via three cases (recolor / triangle / line) with rotations.

```
        [20 B]
       ╱      ╲
   [10 R]   [30 R]
   ╱   ╲    ╱    ╲
  [B]  [B] [B]   [B]    (black NIL leaves elided)

  invariants:
    1. every node R or B
    2. root is B
    3. red node ⇒ both children B
    4. every root→NIL path has the same # of black nodes
```

---

## 12 — B_Trees · O(log_t n)

Each non-root node holds between `t-1` and `2t-1` keys. Insert splits any full node *on the way down*, so the recursion never has to back up.

```
  t=3 (so 2..5 keys per node):

                  [10 | 20]
                 ╱    |    ╲
            [5,7]  [12,17]  [30, 50, 80]

  insert(60):
                  [10 | 20 | 50]      ← node split when full
                 ╱    |    |    ╲
            [5,7] [12,17] [30] [60, 80]
```

---

## 13 — Fibonacci_Heaps · O(1) insert / decrease-key amortized; O(log n) extract-min amortized

A forest of heap-ordered trees in a circular doubly-linked root list. Lazy: `insert` just splices a new tree in. `extract-min` triggers `consolidate` to merge same-degree trees. `decrease-key` cuts the node out, plants it in the root list, and **cascading-cuts** marked ancestors.

```
  root list (circular, points at min):
  ┌─────────────────────────────────────┐
  │  [1] ── [3] ── [5] ── [4]           │
  │   │            │      │             │
  │  [7]          [6]    [9] ── [11]    │
  │                       │              │
  │                      [13]            │
  └─────────────────────────────────────┘
   ▲ min

  decrease-key([13], 0):
    cut [13] out of [9]'s child list,
    add it to root list,
    cascading-cut up the marked chain.
```

---

## 14 — Sorting_Linear_Time (counting sort) · O(n + k)

Non-comparison: count occurrences of each integer in the range `[min, max]`, then expand back. Beats the Ω(n log n) comparison-sort lower bound — but only for small `k`.

```
  arr     = [3, 1, 4, 1, 5, 9, 2, 6, 5]
  values  =  1  2  3  4  5  6  7  8  9
  counts  = [2, 1, 1, 1, 2, 1, 0, 0, 1]

  expand:   1 1 ─ 2 ─ 3 ─ 4 ─ 5 5 ─ 6 ─ ─ ─ 9
  output  = [1, 1, 2, 3, 4, 5, 5, 6, 9]
```

---

## 15 — Dynamic_Programming · O(n) memoized fib, O(m·n) LCS

Top-down memoization for fib (`@lru_cache`). Bottom-up table for longest common subsequence.

```
  fib (memoized):
    fib[i] depends on fib[i-1] + fib[i-2]
    table:  [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ...]

  lcs("ABCBDAB", "BDCABA") = 4   (e.g., "BDAB")

         ""  B  D  C  A  B  A
     "" [ 0  0  0  0  0  0  0 ]
      A [ 0  0  0  0  1  1  1 ]
      B [ 0  1  1  1  1  2  2 ]
      C [ 0  1  1  2  2  2  2 ]
      B [ 0  1  1  2  2  3  3 ]
      D [ 0  1  2  2  2  3  3 ]
      A [ 0  1  2  2  3  3  4 ]
      B [ 0  1  2  2  3  4  4 ]   ← answer in bottom-right
```

---

## 16 — Greedy_Algorithms (activity selection) · O(n log n)

Sort by finish time; greedily keep each activity that starts at-or-after the last chosen one's finish.

```
  intervals ──────────────────►
      finish │
            (1,4)  ──────                               ✓ chosen
            (3,5)        ────                           skip (overlaps)
            (0,6)             ──                        skip
            (5,7)               ──                      ✓ chosen
            (3,9)                  ────                 skip
            (8,11)                       ──             ✓ chosen
            (8,12)                          ──          skip
            (12,16)                            ──────   ✓ chosen
                  └─►  result: 4 activities
```

---

## 17 — Heap_Sort · O(n log n), O(1) extra space

Build a max-heap in place, then repeatedly swap the root with the last unsorted element and re-heapify.

```
  input:  [5, 1, 9, 3, 7, 2, 8, 4, 6]
  build:  [9, 7, 8, 6, 1, 2, 5, 4, 3]   ← max-heap

  swap [9]↔[3], heapify size-1:
          [8, 7, 5, 6, 1, 2, 3, 4 | 9]
  swap [8]↔[4], heapify size-2:
          [7, 6, 5, 4, 1, 2, 3 | 8, 9]
  ... repeat until sorted ...
          [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

---

## 18 — Quick_Sort · avg O(n log n), worst O(n²)

Pivot = last element. Partition so elements ≤ pivot precede it, then recurse on each side.

```
  [5, 1, 9, 3, 7, 2, 8, 4 | 6]   ← pivot = 6

  partition →
  [5, 1, 3, 2, 4 | 6 | 9, 7, 8]
                  ▲
                  pivot in final spot

  recurse on [5, 1, 3, 2, 4]  and  [9, 7, 8]
                ↓                       ↓
        [1, 2, 3, 4, 5]           [7, 8, 9]
```

Worst case (already-sorted, pivot = last) gives O(n²); randomized pivot fixes that in practice.

---

## 19 — Bubble_Sort · O(n²) worst, O(n) best

Repeatedly walk the array, swapping adjacent out-of-order pairs. The early-exit flag lets best-case be O(n) on already-sorted input.

```
  pass 1:  [5, 1, 9, 3] → [1, 5, 3, 9]    (5↔1, 5↔3, 9 already biggest)
  pass 2:  [1, 5, 3, 9] → [1, 3, 5, 9]    (5↔3)
  pass 3:  [1, 3, 5, 9] → [1, 3, 5, 9]    no swaps → exit
```

---

## 20 — Minimum_Spanning_Trees (Kruskal) · O(E log E)

Sort edges by weight; greedily add each edge whose endpoints are in different components (tracked with a disjoint-set forest).

```
  graph:                     sorted edges:
       a ── 4 ── b              (1, e-f)  ✓ add
       │  ╲4    │               (2, c-d)  ✓ add
       4   ╲    3               (3, b-c)  ✓ add
       │    ╲   │               (3, d-f)  ✓ add (joins {a,b,c,d} ↔ {e,f})
       c ── 2 ─ d               (4, a-b)  ✓ add (joins a)
                ╲5              (4, a-c)  skip — already connected
                 e ── 1 ── f    (4, b-d)  skip
                                (5, d-e)  skip
                                ────────
                                MST weight = 1+2+3+3+4 = 13
```

---

## 21 — Single_Source_Shortest_Paths (Dijkstra) · O((V + E) log V)

Heap-based: pop the closest unvisited node, relax its outgoing edges, push improved distances.

```
  graph:                          dist (from a):
       a ─4─► b ─5─► c               a: 0
       │     │      │                b: 4
       2     10     3                c: 2  (via a→c, beats a→b→c)
       ▼     ▼      ▼                d: 5  (via a→c→d)
       c ────┘      d ─4─► e         e: 9  (via a→c→d→e)

  heap trace:
   [(0,a)] → relax b,c
   [(2,c),(4,b)] → pop c, relax d (5)
   [(4,b),(5,d)] → pop b, no improvement
   [(5,d)] → pop d, relax e (9)
   [(9,e)] → pop e, done
```

---

## 22 — All_Pairs_Shortest_Paths (Floyd-Warshall) · O(V³)

DP over allowed intermediates. After processing vertex `k`, `dist[i][j]` is the shortest i→j path that may use any of `0..k` as an intermediate.

```
  starting weight matrix:        final dist matrix:
   0   3   ∞   7                  0   3   5   6
   8   0   2   ∞     ────►        5   0   2   3
   5   ∞   0   1                  3   6   0   1
   2   ∞   ∞   0                  2   5   7   0

  e.g., 0→2 was ∞; via 1 (k=1): 0→1→2 = 3+2 = 5 ✓
        2→0 was 5; via 3 (k=3): 2→3→0 = 1+2 = 3 ✓
```

---

## 23 — Maximum_Flow (Edmonds-Karp) · O(V·E²)

Ford-Fulkerson with BFS for augmenting paths. Each BFS finds a shortest path in the residual graph; bottleneck capacity gets pushed along the path; reverse edges accept the residual.

```
  capacities:               s
                          ╱   ╲
                       10╱     ╲5
                        ▼       ▼
                        a ──15──► b
                        │         │
                       10│         │10
                        ▼         ▼
                          ╲       ╱
                            ─►t◄─

  augmenting path 1 (BFS): s → a → t, bottleneck = 10  (flow=10)
  augmenting path 2 (BFS): s → b → t, bottleneck =  5  (flow=15)
  no more augmenting paths in residual graph → max flow = 15
```

---

## Running

Every file is a runnable script:

```bash
python Heap_Sort.py
python Dijkstra ... # actually:
python Single_Source_Shortest_Paths.py
```

No external dependencies — just CPython 3.10+.

## Reference

CLRS (Cormen, Leiserson, Rivest, Stein) — *Introduction to Algorithms*, 3rd/4th ed. Chapter map roughly: 6 (heap), 8 (linear-time sort), 10 (linked structures), 11 (hash), 12 (BST), 13 (RBT), 15 (DP), 16 (greedy), 18 (B-trees), 19 (Fib heaps), 20 (vEB), 21 (DSF), 22 (graph search), 23 (MST), 24 (SSSP), 25 (APSP), 26 (max flow).
