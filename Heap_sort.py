def heapify(lista, n, i):
    cel_mai_mare = i
    stanga = 2 * i + 1
    dreapta = 2 * i + 2

    if stanga < n and lista[stanga] > lista[cel_mai_mare]:
        cel_mai_mare = stanga
    if dreapta < n and lista[dreapta] > lista[cel_mai_mare]:
        cel_mai_mare = dreapta

    if cel_mai_mare != i:
        lista[i], lista[cel_mai_mare] = lista[cel_mai_mare], lista[i]
        heapify(lista, n, cel_mai_mare)


def heap_sort(lista):
    n = len(lista)

    for i in range(n // 2 - 1, -1, -1):
        heapify(lista, n, i)

    for i in range(n - 1, 0, -1):
        lista[0], lista[i] = lista[i], lista[0]
        heapify(lista, i, 0)

    return lista


lista = [12, 11, 13, 5, 6, 7]
print("Lista initiala:", lista)
print("Lista sortata: ", heap_sort(lista))