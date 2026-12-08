def insertion_sort(galeata):
    for i in range(1, len(galeata)):
        cheie = galeata[i]
        j = i - 1
        while j >= 0 and galeata[j] > cheie:
            galeata[j + 1] = galeata[j]
            j -= 1
        galeata[j + 1] = cheie
    return galeata


def bucket_sort(lista):
    n = len(lista)
    if n == 0:
        return lista

    galeti = [[] for _ in range(n)]

    for numar in lista:
        index = int(numar * n)
        if index == n:
            index = n - 1
        galeti[index].append(numar)

    rezultat = []
    for galeata in galeti:
        rezultat.extend(insertion_sort(galeata))

    return rezultat


lista = [0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]
print("Lista initiala:", lista)
print("Lista sortata: ", bucket_sort(lista))