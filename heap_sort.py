def _heapify(a, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and a[left] > a[largest]:
        largest = left
    if right < n and a[right] > a[largest]:
        largest = right

    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        _heapify(a, n, largest)


def heap_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        _heapify(a, n, i)
    for i in range(n - 1, 0, -1):
        a[i], a[0] = a[0], a[i]
        _heapify(a, i, 0)
    return a


if __name__ == "__main__":
    v = [12, 11, 13, 5, 6, 7]
    print("Initial:", v)
    print("Heap Sort:", heap_sort(v))
