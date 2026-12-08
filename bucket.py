def bucket_sort(arr):
    n = len(arr)

    if n == 0:
        return arr

    buckets = [[] for _ in range(n)]

    # Distribuirea elementelor în bucket-uri
    min_val = min(arr)
    max_val = max(arr)

    for x in arr:
        if max_val == min_val:
            index = 0
        else:
            index = int((x - min_val) / (max_val - min_val) * (n - 1))

        buckets[index].append(x)

    # Sortarea fiecărui bucket
    for bucket in buckets:
        bucket.sort()

    # Reunirea elementelor
    result = []
    for bucket in buckets:
        result += bucket

    return result


# Exemplu
v = [0.42, 0.32, 0.75, 0.12, 0.89, 0.55, 0.23]

print("Vector nesortat:", v)
print("Vector sortat:", bucket_sort(v))