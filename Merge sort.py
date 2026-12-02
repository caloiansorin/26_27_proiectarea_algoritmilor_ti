def merge_sort(lista):
    if len(lista) <= 1:
        return lista

    mijloc = len(lista) // 2

    stanga = merge_sort(lista[:mijloc])
    dreapta = merge_sort(lista[mijloc:])

    rezultat = []

    while len(stanga) > 0 and len(dreapta) > 0:
        if stanga[0] < dreapta[0]:
            rezultat.append(stanga[0])
            stanga.pop(0)
        else:
            rezultat.append(dreapta[0])
            dreapta.pop(0)

    rezultat = rezultat + stanga + dreapta

    return rezultat


numere = [6, 2, 2, 32, 11]

print(merge_sort(numere))