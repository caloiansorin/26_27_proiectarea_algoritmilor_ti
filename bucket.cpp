#include <iostream>
#include <vector>
#include <algorithm>

void bucketSort(std::vector<int>& arr) {
    int n = arr.size();
    if (n <= 1) {
        return;
    }

    int maxVal = *std::max_element(arr.begin(), arr.end());
    int minVal = *std::min_element(arr.begin(), arr.end());
    int range = maxVal - minVal + 1;
    int bucketCount = n;

    std::vector<std::vector<int>> buckets(bucketCount);

    for (int i = 0; i < n; i++) {
        int index = ((arr[i] - minVal) * bucketCount) / range;
        buckets[index].push_back(arr[i]);
    }

    int k = 0;
    for (int i = 0; i < bucketCount; i++) {
        std::sort(buckets[i].begin(), buckets[i].end());
        for (int val : buckets[i]) {
            arr[k++] = val;
        }
    }
}

int main() {
    std::vector<int> arr = {64, 34, 25, 12, 22, 11, 90};

    bucketSort(arr);

    for (int x : arr) {
        std::cout << x << " ";
    }
    std::cout << std::endl;

    return 0;
}
