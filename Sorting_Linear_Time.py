#implement counting sort: a non-comparison O(n + k) sort for integers
#in a known range. Allocate a `counts` array, accumulate occurrences,
#then expand back into output by stable position.

def counting_sort(arr: list) -> list:
    if not arr:
        return arr
    lo, hi = min(arr), max(arr)
    counts = [0] * (hi - lo + 1)
    for v in arr:
        counts[v - lo] += 1
    out = []
    for i, c in enumerate(counts):
        out.extend([i + lo] * c)
    return out


if __name__ == "__main__":
    data = [5, 1, 9, 3, 7, 2, 8, 4, 6, 1, 3, 7, 2]
    print("input :", data)
    print("sorted:", counting_sort(data))
