#include <iostream>
#include <vector>
using namespace std;
void heapify(vector<int>& arr, int n, int i) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;
    if (left < n && arr[left] > arr[largest]) {
        largest = left;
    }
    if (right < n && arr[right] > arr[largest]) {
        largest = right;
    }
    if (largest != i) {
        swap(arr[i], arr[largest]);
        heapify(arr, n, largest);
    }
}
void heapSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = n / 2 - 1; i >= 0; i--) {
        heapify(arr, n, i);
    }
      while (n>1){
        swap(arr[0], arr[n-1]);
        heapify(arr, n-1, 0);
        n--;
      }
}
int main() {
    vector<int> arr;
    int n, elem;
    cout << "introd nr elem\n";
    cin >> n;
    cout << "Introd elementele: \n";
    for (int i=0;i<n;i++)
    {
            cin >> elem;
            arr.push_back(elem);
    }
    heapSort(arr);
    cout << "Sorted array: ";
    for (int x : arr) {
        cout << x << " ";
    }
    cout << endl;
    return 0;
}
