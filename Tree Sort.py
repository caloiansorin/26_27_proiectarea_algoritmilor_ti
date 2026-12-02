def tree_sort(arr):

    def inserare(radacina, valoare):
        if radacina is None:
            return [valoare, None, None]

        if valoare < radacina[0]:
            radacina[1] = inserare(radacina[1], valoare)
        else:
            radacina[2] = inserare(radacina[2], valoare)

        return radacina

    radacina = None

    for i in range(len(arr)):
        radacina = inserare(radacina, arr[i])

    rezultat = []

    def parcurgere(radacina):
        if radacina is not None:
            parcurgere(radacina[1])
            rezultat.append(radacina[0])
            parcurgere(radacina[2])

    parcurgere(radacina)

    return rezultat


numere = [64, 25, 12, 22, 11]

print("Lista initiala:", numere)
print("Lista sortata:", tree_sort(numere))