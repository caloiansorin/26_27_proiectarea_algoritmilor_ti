def intoarce(lista, k):
    stanga = 0
    while stanga < k:
        lista[stanga], lista[k] = lista[k], lista[stanga]
        stanga += 1
        k -= 1


def flipping_sort(lista):
    n = len(lista)
    for marime in range(n, 1, -1):
        poz_max = 0
        for i in range(1, marime):
            if lista[i] > lista[poz_max]:
                poz_max = i

        if poz_max != marime - 1:
            intoarce(lista, poz_max)
            intoarce(lista, marime - 1)

    return lista


lista = [23, 10, 20, 11, 12, 6, 7]
print("Lista initiala:", lista)
print("Lista sortata: ", flipping_sort(lista))