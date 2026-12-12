def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1


if __name__ == "__main__":
    v = [10, 23, 45, 70, 11, 15]
    x = 70
    print(f"Vector: {v}, cautam {x} -> index: {linear_search(v, x)}")
