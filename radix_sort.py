"""
Algoritm: Radix Sort (Sortare radix)
Descriere: Sortează stabil numere întregi după fiecare cifră, de la unități
           spre cifrele cele mai semnificative. Acceptă și valori negative.
Complexitate Timp: O(d * (n + 10)), unde d este numărul maxim de cifre.
Complexitate Spațiu: O(n + 10).
"""

def _sort_non_negative(values):
    if not values:
        return values

    exponent = 1
    max_value = max(values)

    while max_value // exponent > 0:
        counts = [0] * 10
        output = [0] * len(values)

        for value in values:
            digit = (value // exponent) % 10
            counts[digit] += 1

        for i in range(1, 10):
            counts[i] += counts[i - 1]

        for value in reversed(values):
            digit = (value // exponent) % 10
            counts[digit] -= 1
            output[counts[digit]] = value

        values = output
        exponent *= 10

    return values


def radix_sort(arr):
    if not all(isinstance(value, int) for value in arr):
        raise TypeError("Radix Sort acceptă doar numere întregi.")

    negatives = _sort_non_negative([-value for value in arr if value < 0])
    non_negatives = _sort_non_negative([value for value in arr if value >= 0])
    arr[:] = [-value for value in reversed(negatives)] + non_negatives
    return arr


if __name__ == "__main__":
    date_test = [170, -45, 75, -90, 802, 24, 2, 66]
    print("Lista inițială:", date_test)
    print("Lista sortată (Radix Sort):", radix_sort(date_test))
