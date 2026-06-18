#include "sorting.h"
#include <algorithm>
#include <cmath>
#include <cstring>

// reference: https://en.wikipedia.org/wiki/Bitonic_sorter
// diimplementasi pake iterative version biar gampang

static void bitonic_merge(int* arr, int low, int cnt, bool ascending) {
    if (cnt <= 1) return;
    
    // nyari power of 2 terdekat... wait bitonic sort require power of 2
    int k = cnt / 2;
    for (int i = low; i < low + k; i++) {
        bool should_swap = ascending ? (arr[i] > arr[i + k]) : (arr[i] < arr[i + k]);
        if (should_swap) {
            int temp = arr[i];
            arr[i] = arr[i + k];
            arr[i + k] = temp;
        }
    }
    bitonic_merge(arr, low, k, ascending);
    bitonic_merge(arr, low + k, k, ascending);
}

static void bitonic_sort_recursive(int* arr, int low, int cnt, bool ascending) {
    if (cnt <= 1) return;
    
    int k = cnt / 2;
    bitonic_sort_recursive(arr, low, k, true);
    bitonic_sort_recursive(arr, low + k, k, false);
    bitonic_merge(arr, low, cnt, ascending);
}

void cpu_bitonic_sort(int* data, int n) {
    // cari nearest power of 2 (harus power of 2 for bitonic sort)
    int po2 = 1;
    while (po2 < n) po2 <<= 1;
    
    // allocate baru, copy + padding
    int* padded = new int[po2];
    memcpy(padded, data, n * sizeof(int));
    // padding pake nilai max
    for (int i = n; i < po2; i++) {
        padded[i] = INT_MAX;
    }
    
    bitonic_sort_recursive(padded, 0, po2, true);
    
    // copy balik
    memcpy(data, padded, n * sizeof(int));
    delete[] padded;
}

#ifdef USE_CUDA
// GPU implementation in sorting.cu
#endif
