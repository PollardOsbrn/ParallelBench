#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>
#include "sorting.h"

// Simple unit tests - nothing fancy, just make sure sorting works

bool is_sorted(const int* data, int n) {
    for (int i = 1; i < n; i++) {
        if (data[i-1] > data[i]) return false;
    }
    return true;
}

void test_basic_sort() {
    std::vector<int> data = {5, 3, 1, 4, 2};
    cpu_bitonic_sort(data.data(), data.size());
    assert(is_sorted(data.data(), data.size()));
    std::cout << "PASS: basic sort\n";
}

void test_sorted_input() {
    std::vector<int> data = {1, 2, 3, 4, 5};
    cpu_bitonic_sort(data.data(), data.size());
    assert(is_sorted(data.data(), data.size()));
    std::cout << "PASS: already sorted\n";
}

void test_reverse_sorted() {
    std::vector<int> data = {5, 4, 3, 2, 1};
    cpu_bitonic_sort(data.data(), data.size());
    assert(is_sorted(data.data(), data.size()));
    std::cout << "PASS: reverse sorted\n";
}

void test_duplicates() {
    std::vector<int> data = {3, 1, 3, 1, 3};
    cpu_bitonic_sort(data.data(), data.size());
    assert(is_sorted(data.data(), data.size()));
    std::cout << "PASS: duplicates\n";
}

void test_single_element() {
    std::vector<int> data = {42};
    cpu_bitonic_sort(data.data(), data.size());
    assert(is_sorted(data.data(), data.size()));
    std::cout << "PASS: single element\n";
}

void test_large() {
    int n = 10000;
    std::vector<int> data(n);
    srand(123);
    for (int i = 0; i < n; i++) data[i] = rand();
    
    cpu_bitonic_sort(data.data(), n);
    assert(is_sorted(data.data(), n));
    std::cout << "PASS: large array (" << n << " elements)\n";
}

int main() {
    std::cout << "Running sorting tests...\n\n";
    
    test_basic_sort();
    test_sorted_input();
    test_reverse_sorted();
    test_duplicates();
    test_single_element();
    test_large();
    
    std::cout << "\nAll tests passed!\n";
    return 0;
}
