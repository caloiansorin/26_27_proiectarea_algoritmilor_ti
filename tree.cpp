#include <iostream>
#include <vector>

struct Node {
    int key;
    Node* left;
    Node* right;

    Node(int item) : key(item), left(nullptr), right(nullptr) {}
};

Node* insert(Node* root, int key) {
    if (root == nullptr) {
        return new Node(key);
    }

    if (key < root->key) {
        root->left = insert(root->left, key);
    } else {
        root->right = insert(root->right, key);
    }

    return root;
}

void storeSorted(Node* root, std::vector<int>& arr, int& i) {
    if (root != nullptr) {
        storeSorted(root->left, arr, i);
        arr[i++] = root->key;
        storeSorted(root->right, arr, i);
    }
}

void deleteTree(Node* root) {
    if (root != nullptr) {
        deleteTree(root->left);
        deleteTree(root->right);
        delete root;
    }
}

void treeSort(std::vector<int>& arr) {
    if (arr.empty()) {
        return;
    }

    Node* root = nullptr;
    for (int x : arr) {
        root = insert(root, x);
    }

    int i = 0;
    storeSorted(root, arr, i);
    deleteTree(root);
}

int main() {
    std::vector<int> arr = {64, 34, 25, 12, 22, 11, 90};

    treeSort(arr);

    for (int x : arr) {
        std::cout << x << " ";
    }
    std::cout << std::endl;

    return 0;
}
