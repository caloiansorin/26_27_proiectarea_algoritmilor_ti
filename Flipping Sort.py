def flipping_sort(lista):
    n = len(lista)

    for i in range(n - 1, 0, -1):
        maxim = lista.index(max(lista[:i + 1]))

        lista[:maxim + 1] = lista[:maxim + 1][::-1]

        lista[:i + 1] = lista[:i + 1][::-1]

    return lista


numere = [64, 25, 12, 22, 11]

print("Lista initiala:", numere)
print("Lista sortata:", flipping_sort(numere))