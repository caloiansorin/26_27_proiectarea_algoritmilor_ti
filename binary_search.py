def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    v = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    x = 23
    print(f"Vector sortat: {v}, cautam {x} -> index: {binary_search(v, x)}")
