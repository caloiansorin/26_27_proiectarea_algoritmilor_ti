def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    # Verificăm copilul stâng
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Verificăm copilul drept
    if right < n and arr[right] > arr[largest]:
        largest = right

    # Dacă rădăcina nu este cel mai mare element
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    n = len(arr)

    # Construim heap-ul
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extragem elementele din heap
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    return arr


# Exemplu
v = [12, 11, 13, 5, 6, 7]

print("Vector nesortat:", v)
print("Vector sortat:", heap_sort(v))