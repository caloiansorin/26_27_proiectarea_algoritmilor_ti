def heap_sort(arr):
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        j = i

        while True:
            maxim = j
            stanga = 2 * j + 1
            dreapta = 2 * j + 2

            if stanga < n and arr[stanga] > arr[maxim]:
                maxim = stanga

            if dreapta < n and arr[dreapta] > arr[maxim]:
                maxim = dreapta

            if maxim == j:
                break

            arr[j], arr[maxim] = arr[maxim], arr[j]
            j = maxim

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]

        j = 0

        while True:
            maxim = j
            stanga = 2 * j + 1
            dreapta = 2 * j + 2

            if stanga < i and arr[stanga] > arr[maxim]:
                maxim = stanga

            if dreapta < i and arr[dreapta] > arr[maxim]:
                maxim = dreapta

            if maxim == j:
                break

            arr[j], arr[maxim] = arr[maxim], arr[j]
            j = maxim

    return arr


numere = [64, 25, 12, 22, 11]

print("Lista initiala:", numere)
print("Lista sortata:", heap_sort(numere))