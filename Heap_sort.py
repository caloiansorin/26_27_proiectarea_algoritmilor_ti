def heap_sort(arr):
    n = len(arr)

    def heapify(n, i):
        largest = i          # radacina
        left = 2 * i + 1     # copilul stang
        right = 2 * i + 2    # copilul drept

        if left < n and arr[left] > arr[largest]:
            largest = left
        if right < n and arr[right] > arr[largest]:
            largest = right

        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            heapify(n, largest)

    # construieste max-heap-ul
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    # extrage elementele unul cate unul de la final
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(i, 0)

numere = [12, 11, 13, 5, 6, 7]
heap_sort(numere)
print("Sortat:", numere)
