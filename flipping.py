def flip(arr, k):
    left = 0
    right = k

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1


def flipping_sort(arr):
    n = len(arr)

    for curr_size in range(n, 1, -1):
        max_index = arr.index(max(arr[:curr_size]))

        if max_index != curr_size - 1:
            flip(arr, max_index)
            flip(arr, curr_size - 1)

    return arr


# Exemplu
v = [3, 6, 1, 8, 2, 5]

print("Vector nesortat:", v)
print("Vector sortat:", flipping_sort(v))