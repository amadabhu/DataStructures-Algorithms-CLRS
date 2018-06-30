#implement quick sort using the Lomuto partition scheme: pick the last
#element as the pivot, partition so smaller elements precede it, then
#recurse on the two halves. Sorts in place.

def partition(arr: list, lo: int, hi: int) -> int:
    pivot = arr[hi]
    i = lo - 1
    for j in range(lo, hi):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
    return i + 1


def quick_sort(arr: list, lo: int = 0, hi: int = None) -> list:
    if hi is None:
        hi = len(arr) - 1
    if lo < hi:
        p = partition(arr, lo, hi)
        quick_sort(arr, lo, p - 1)
        quick_sort(arr, p + 1, hi)
    return arr


if __name__ == "__main__":
    data = [5, 1, 9, 3, 7, 2, 8, 4, 6]
    print("input :", data)
    print("sorted:", quick_sort(data.copy()))
