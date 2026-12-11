#include <iostream>
#include <vector>
#include <algorithm>
#include <math.h>
using namespace std;
void bucketSort(vector<int>& arr, int k) {
    int maxv=arr[0];
    for (int x : arr)
    {
        if (x>maxv)
            maxv=x;
    }
    vector<vector<int>> buckets(k);
    for (int x : arr) {
        int index = floor((k * x)/(1+maxv));
        buckets[index].push_back(x);
    }
    for (auto& bucket : buckets) {
        sort(bucket.begin(), bucket.end());
    }
    int index = 0;
    for (auto& bucket : buckets) {
        for (int x : bucket) {
            arr[index++] = x;
        }
    }
}
int main() {
    vector<int> arr;
    int n, elem;
    cout << "introd nr elemente: \n";
    cin >> n;
    cout << "introd elementele: \n";
    for (int i=0;i<n;i++)
    {
        cin >> elem;
        arr.push_back(elem);
    }
    int k;
    cout << "Introd nr buckets:\n ";
    cin >> k;
    bucketSort(arr, k);
    cout << "Vectorul sortat: ";
    for (float x : arr)
    {
        cout << x << " ";
    }
    cout << endl;
    return 0;
}
