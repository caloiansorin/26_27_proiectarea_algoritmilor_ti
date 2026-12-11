#include <iostream>
#include <vector>
using namespace std;

struct Node {
    int val;
    Node* left;
    Node* right;

    Node(int value) {
        val = value;
        left = nullptr;
        right = nullptr;
    }
};
Node* insert(Node* root, int value) {
    if (root == nullptr) {
        return new Node(value);
    }

    if (value < root->val) {
        root->left = insert(root->left, value);
    } else {
        root->right = insert(root->right, value);
    }
    return root;
}
void inorder(Node* root, vector<int>& result) {
    if (root == nullptr) {
        return;
    }
    inorder(root->left, result);
    result.push_back(root->val);
    inorder(root->right, result);
}

void deleteTree(Node* root) {
    if (root == nullptr) {
        return;
    }
    deleteTree(root->left);
    deleteTree(root->right);
    delete root;
}
void treeSort(vector<int>& arr) {
    Node* root = nullptr;
    for (int x : arr) {
        root = insert(root, x);
    }
    vector<int> result;
    inorder(root, result);
    arr = result;
    deleteTree(root);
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
    treeSort(arr);
    cout << "Sorted array: ";
    for (int x : arr) {
        cout << x << " ";
    }
    cout << endl;
    return 0;
}
