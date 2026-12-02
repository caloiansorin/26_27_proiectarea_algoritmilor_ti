def radix_sort(lista):
    maxim = max(lista)
    pozitie = 1

    while maxim // pozitie > 0:
        buckets = [[] for i in range(10)]

        for numar in lista:
            cifra = (numar // pozitie) % 10
            buckets[cifra].append(numar)

        lista = []

        for bucket in buckets:
            lista = lista + bucket

        pozitie = pozitie * 10

    return lista


numere = [14, 5, 1, 62, 511]

print("Lista initiala:", numere)
print("Lista sortata:", radix_sort(numere))