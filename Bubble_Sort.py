#implement bubble sort with the early-exit optimization: if a full pass
#makes no swaps, the array is already sorted and we can stop.

def bubble_sort(arr: list) -> list:
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    data = [5, 1, 9, 3, 7, 2, 8, 4, 6]
    print("input          :", data)
    print("sorted         :", bubble_sort(data.copy()))
    print("already sorted :", bubble_sort([1, 2, 3, 4, 5]))
