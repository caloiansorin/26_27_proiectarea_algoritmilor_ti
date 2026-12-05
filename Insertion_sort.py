def insertion_sort(lista):
    for i in range(1, len(lista)):
        curent = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > curent:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = curents
    return lista


numere = [6, 1, 3, 9, 0]
print("Lista nesortată:", numere)
insertion_sort(numere)
print("Lista sortată:", numere)

# primul element il las pe prima pozitie, pentru ca presupun ca acolo e locul lui / fiind doar un element, nu am de unde stii daca e < / >
# iau cate un element pe rand si il inserez pe pozitia corecta
# 6 1 3 9 0
# 1 6 3 9 0
# 1 3 6 9 0
# 0 1 3 6 9