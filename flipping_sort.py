def _flip(a, k):
    a[:k + 1] = reversed(a[:k + 1])


def flipping_sort(arr):
    a = arr.copy()
    curr_size = len(a)
    while curr_size > 1:
        max_idx = a.index(max(a[:curr_size]))
        if max_idx != curr_size - 1:
            if max_idx != 0:
                _flip(a, max_idx)
            _flip(a, curr_size - 1)
        curr_size -= 1
    return a


if __name__ == "__main__":
    v = [23, 10, 20, 11, 12, 6, 7]
    print("Initial:", v)
    print("Flipping (Pancake) Sort:", flipping_sort(v))
