def radix_sort(arr):
    if len(arr) == 0:
        return arr

    max_num = max(arr)
    exp = 1

    while max_num // exp > 0:
        n = len(arr)
        output = [0] * n
        count = [0] * 10

        # Numărarea cifrelor
        for num in arr:
            index = (num // exp) % 10
            count[index] += 1

        # Pozițiile cumulative
        for i in range(1, 10):
            count[i] += count[i - 1]

        # Construirea vectorului sortat
        for i in range(n - 1, -1, -1):
            index = (arr[i] // exp) % 10
            output[count[index] - 1] = arr[i]
            count[index] -= 1

        arr = output
        exp *= 10

    return arr


# Exemplu
v = [170, 45, 75, 90, 802, 24, 2, 66]

print("Vector nesortat:", v)
print("Vector sortat:", radix_sort(v))