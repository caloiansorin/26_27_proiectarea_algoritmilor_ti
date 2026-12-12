"""
Algoritm: Bucket Sort (Sortare prin compartimente)
Descriere: Distribuie valorile numerice în compartimente, sortează fiecare
           compartiment și concatenează rezultatele.
Complexitate Timp: O(n + k) în medie, unde k este numărul de compartimente.
Complexitate Spațiu: O(n + k).
"""

def bucket_sort(arr):
    if len(arr) < 2:
        return arr

    min_value = min(arr)
    max_value = max(arr)
    if min_value == max_value:
        return arr

    buckets = [[] for _ in arr]
    value_range = max_value - min_value

    for value in arr:
        bucket_index = int((value - min_value) / value_range * len(buckets))
        bucket_index = min(bucket_index, len(buckets) - 1)
        buckets[bucket_index].append(value)

    index = 0
    for bucket in buckets:
        bucket.sort()
        for value in bucket:
            arr[index] = value
            index += 1

    return arr


if __name__ == "__main__":
    date_test = [0.42, -0.32, 0.23, 0.52, 0.25, 0.47, 0.51]
    print("Lista inițială:", date_test)
    print("Lista sortată (Bucket Sort):", bucket_sort(date_test))
