def counting_sort(lista):
    if len(lista) == 0:
        return lista

    maxim = max(lista)
    numarare = [0] * (maxim + 1)

    for numar in lista:
        numarare[numar] += 1

    rezultat = []
    for valoare in range(len(numarare)):
        for _ in range(numarare[valoare]):
            rezultat.append(valoare)

    return rezultat


lista = [4, 2, 2, 8, 3, 3, 1]
print("Lista initiala:", lista)
print("Lista sortata: ", counting_sort(lista))