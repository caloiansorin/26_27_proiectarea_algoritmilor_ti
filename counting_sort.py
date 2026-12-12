def counting_sort(arr):
    if not arr:
        return []
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1

    sorted_arr = []
    for val, freq in enumerate(count):
        sorted_arr.extend([val] * freq)
    return sorted_arr


if __name__ == "__main__":
    v = [4, 2, 2, 8, 3, 3, 1]
    print("Initial:", v)
    print("Counting Sort:", counting_sort(v))
