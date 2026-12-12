"""
Algoritm: Heap Sort (Sortare prin heap)
Descriere: Construiește un max-heap și mută repetat maximul la finalul
           porțiunii nesortate.
Complexitate Timp: O(n log n) în toate cazurile.
Complexitate Spațiu: O(1) - sortare in-place.
"""

def _sift_down(arr, root, end):
    while 2 * root + 1 < end:
        child = 2 * root + 1
        larger_child = child

        if child + 1 < end and arr[child] < arr[child + 1]:
            larger_child = child + 1

        if arr[root] >= arr[larger_child]:
            return

        arr[root], arr[larger_child] = arr[larger_child], arr[root]
        root = larger_child


def heap_sort(arr):
    size = len(arr)

    for root in range(size // 2 - 1, -1, -1):
        _sift_down(arr, root, size)

    for end in range(size - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        _sift_down(arr, 0, end)

    return arr


if __name__ == "__main__":
    date_test = [12, 11, 13, 5, 6, 7]
    print("Lista inițială:", date_test)
    print("Lista sortată (Heap Sort):", heap_sort(date_test))
