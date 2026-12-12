"""
Algoritm: Counting Sort (Sortare prin numărare)
Descriere: Numără aparițiile fiecărei valori întregi și reconstruiește lista
           în ordine, fără comparații între elemente.
Complexitate Timp: O(n + k), unde k este intervalul valorilor.
Complexitate Spațiu: O(k).
"""

def counting_sort(arr):
    if not arr:
        return arr

    if not all(isinstance(value, int) for value in arr):
        raise TypeError("Counting Sort acceptă doar numere întregi.")

    min_value = min(arr)
    max_value = max(arr)
    counts = [0] * (max_value - min_value + 1)

    for value in arr:
        counts[value - min_value] += 1

    index = 0
    for offset, count in enumerate(counts):
        for _ in range(count):
            arr[index] = offset + min_value
            index += 1

    return arr


if __name__ == "__main__":
    date_test = [4, -2, 2, 8, 3, 3, -2]
    print("Lista inițială:", date_test)
    print("Lista sortată (Counting Sort):", counting_sort(date_test))
