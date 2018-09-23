#implement heap sort: build a max-heap in place, then repeatedly swap
#the root with the last element of the unsorted prefix and re-heapify.

def heapify(arr: list, n: int, i: int) -> None:
    largest = i
    l, r = 2 * i + 1, 2 * i + 2
    if l < n and arr[l] > arr[largest]:
        largest = l
    if r < n and arr[r] > arr[largest]:
        largest = r
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr: list) -> list:
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    return arr


if __name__ == "__main__":
    data = [5, 1, 9, 3, 7, 2, 8, 4, 6]
    print("input :", data)
    print("sorted:", heap_sort(data.copy()))
