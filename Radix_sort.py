def sortare_dupa_cifra(lista, pozitie):
    galeti = [[] for _ in range(10)]

    for numar in lista:
        cifra = (numar // pozitie) % 10
        galeti[cifra].append(numar)

    rezultat = []
    for galeata in galeti:
        rezultat.extend(galeata)
    return rezultat


def radix_sort(lista):
    if len(lista) == 0:
        return lista

    maxim = max(lista)
    pozitie = 1
    while maxim // pozitie > 0:
        lista = sortare_dupa_cifra(lista, pozitie)
        pozitie *= 10

    return lista


lista = [170, 45, 75, 90, 802, 24, 2, 66]
print("Lista initiala:", lista)
print("Lista sortata: ", radix_sort(lista))