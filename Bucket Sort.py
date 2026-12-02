def bucket_sort(lista):
    buckets = [[] for i in range(10)]

    for numar in lista:
        index = int(numar * 10)
        buckets[index].append(numar)

    rezultat = []

    for bucket in buckets:
        bucket.sort()
        rezultat = rezultat + bucket

    return rezultat


numere = [0.1, 0.32, 0.33, 0.13, 0.25, 0.4, 0.76]

print("Lista initiala:", numere)
print("Lista sortata:", bucket_sort(numere))