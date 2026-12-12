def _counting_sort_by_digit(a, exp):
    n = len(a)
    output = [0] * n
    count = [0] * 10

    for i in range(n):
        index = (a[i] // exp) % 10
        count[index] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for i in range(n - 1, -1, -1):
        index = (a[i] // exp) % 10
        output[count[index] - 1] = a[i]
        count[index] -= 1

    for i in range(n):
        a[i] = output[i]


def radix_sort(arr):
    if not arr:
        return []
    a = arr.copy()
    max_val = max(a)
    exp = 1
    while max_val // exp > 0:
        _counting_sort_by_digit(a, exp)
        exp *= 10
    return a


if __name__ == "__main__":
    v = [170, 45, 75, 90, 802, 24, 2, 66]
    print("Initial:", v)
    print("Radix Sort:", radix_sort(v))
