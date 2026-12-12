"""
Algoritm: Tree Sort (Sortare prin arbore binar de căutare)
Descriere: Inserează valorile într-un arbore binar de căutare și le extrage
           printr-o parcurgere în ordine.
Complexitate Timp: O(n log n) în medie, O(n^2) în cazul defavorabil.
Complexitate Spațiu: O(n).
"""

class _Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.count = 1


def tree_sort(arr):
    if len(arr) < 2:
        return arr

    root = _Node(arr[0])

    for value in arr[1:]:
        current = root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = _Node(value)
                    break
                current = current.left
            elif value > current.value:
                if current.right is None:
                    current.right = _Node(value)
                    break
                current = current.right
            else:
                current.count += 1
                break

    stack = []
    current = root
    index = 0

    while stack or current is not None:
        while current is not None:
            stack.append(current)
            current = current.left

        current = stack.pop()
        for _ in range(current.count):
            arr[index] = current.value
            index += 1
        current = current.right

    return arr


if __name__ == "__main__":
    date_test = [5, 3, 7, 3, 2, 8, 5]
    print("Lista inițială:", date_test)
    print("Lista sortată (Tree Sort):", tree_sort(date_test))
