def bucket_sort(arr):
    if not arr:
        return []
    n = len(arr)
    buckets = [[] for _ in range(n)]

    for num in arr:
        idx = int(num * n)
        if idx == n:
            idx = n - 1
        buckets[idx].append(num)

    for bucket in buckets:
        bucket.sort()

    sorted_arr = []
    for bucket in buckets:
        sorted_arr.extend(bucket)
    return sorted_arr


if __name__ == "__main__":
    v = [0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]
    print("Initial:", v)
    print("Bucket Sort:", bucket_sort(v))
