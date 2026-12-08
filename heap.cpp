#include <iostream>
#include <vector>
using namespace std;

void heapify(vector<int> &v, int n, int i)
{
    int maxim = i;
    int stanga = 2 * i + 1;
    int dreapta = 2 * i + 2;

    if (stanga < n && v[stanga] > v[maxim])
        maxim = stanga;

    if (dreapta < n && v[dreapta] > v[maxim])
        maxim = dreapta;

    if (maxim != i)
    {
        swap(v[i], v[maxim]);
        heapify(v, n, maxim);
    }
}

void heapSort(vector<int> &v)
{
    int n = v.size();

    // Construiește max-heap-ul
    for (int i = n / 2 - 1; i >= 0; i--)
        heapify(v, n, i);

    // Mută maximul la final, pe rând
    for (int i = n - 1; i > 0; i--)
    {
        swap(v[0], v[i]);
        heapify(v, i, 0);
    }
}

int main()
{
    vector<int> v = {12, 11, 13, 5, 6, 7};

    heapSort(v);

    for (int x : v)
        cout << x << ' ';

    return 0;
}