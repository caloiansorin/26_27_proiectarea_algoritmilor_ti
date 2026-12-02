def insertion_sort(lista):
    for i in range(1, len(lista)):
        numar = lista[i]
        j = i - 1

        while j >= 0 and lista[j] > numar:
            lista[j + 1] = lista[j]
            j -= 1

        lista[j + 1] = numar

    return lista


numere = [6, 2, 3, 32, 11]

print("Lista initiala:", numere)
print("Lista sortata:", insertion_sort(numere))