# Metode de Sortare și Căutare — Proiectarea Algoritmilor (PA)

Acest pachet conține implementările în Python ale metodelor de sortare și căutare studiate la seminar și laborator.

## 1. Algoritmi de sortare (10 metode)

| Algoritm | Fișier | Complexitate timp (Medie) | Complexitate timp (Defavorabil) | Memorie |
| :--- | :--- | :--- | :--- | :--- |
| **Bubble Sort** | `bubble_sort.py` | $O(n^2)$ | $O(n^2)$ | $O(1)$ |
| **Selection Sort** | `selection_sort.py` | $O(n^2)$ | $O(n^2)$ | $O(1)$ |
| **Insertion Sort** | `insertion_sort.py` | $O(n^2)$ | $O(n^2)$ | $O(1)$ |
| **Merge Sort** | `merge_sort.py` | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ |
| **Quick Sort** | `quick_sort.py` | $O(n \log n)$ | $O(n^2)$ | $O(\log n)$ |
| **Heap Sort** | `heap_sort.py` | $O(n \log n)$ | $O(n \log n)$ | $O(1)$ |
| **Counting Sort** | `counting_sort.py` | $O(n + k)$ | $O(n + k)$ | $O(k)$ |
| **Radix Sort** | `radix_sort.py` | $O(d \cdot (n + k))$ | $O(d \cdot (n + k))$ | $O(n + k)$ |
| **Bucket Sort** | `bucket_sort.py` | $O(n + k)$ | $O(n^2)$ | $O(n + k)$ |
| **Flipping (Pancake) Sort** | `flipping_sort.py` | $O(n^2)$ | $O(n^2)$ | $O(1)$ |

## 2. Algoritmi de căutare (2 metode)

| Algoritm | Fișier | Condiție | Complexitate timp |
| :--- | :--- | :--- | :--- |
| **Căutare liniară (Linear Search)** | `linear_search.py` | Funcționează pe orice vector | $O(n)$ |
| **Căutare binară (Binary Search)** | `binary_search.py` | Vectorul trebuie să fie sortat | $O(\log n)$ |

## Mod de rulare
Fiecare fișier poate fi rulat individual din terminal:
```bash
python counting_sort.py
```
