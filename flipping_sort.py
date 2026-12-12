"""
Algoritm: Flipping Sort (Pancake Sort)
Descriere: Aduce maximul prefixului nesortat la început printr-o răsturnare,
           apoi îl mută la final printr-o a doua răsturnare.
Complexitate Timp: O(n^2).
Complexitate Spațiu: O(1), în afara spațiului temporar folosit la răsturnare.
"""

def _flip(arr, end):
    arr[:end + 1] = reversed(arr[:end + 1])


def flipping_sort(arr):
    for end in range(len(arr) - 1, 0, -1):
        max_index = max(range(end + 1), key=arr.__getitem__)

        if max_index == end:
            continue

        if max_index > 0:
            _flip(arr, max_index)
        _flip(arr, end)

    return arr


if __name__ == "__main__":
    date_test = [23, 10, 20, 11, 12, 6, 7]
    print("Lista inițială:", date_test)
    print("Lista sortată (Flipping Sort):", flipping_sort(date_test))
