def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and key < a[j]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


if __name__ == "__main__":
    v = [12, 11, 13, 5, 6]
    print("Initial:", v)
    print("Insertion Sort:", insertion_sort(v))
