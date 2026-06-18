#include "sorting.h"
#include <cuda_runtime.h>
#include <device_launch_parameters.h>

// bitonic sort CUDA kernel
// tiap thread urus 2 element dan swap sesuai direction

__global__ void bitonic_sort_kernel(int* data, int j, int k, int n) {
    unsigned int idx = threadIdx.x + blockIdx.x * blockDim.x;
    
    if (idx >= n / 2) return;
    
    // calculate which pair this thread handles
    // honestly this took me ages to debug, ternyata byte offset
    unsigned int ixj = idx ^ j;
    
    if (ixj > idx) {
        bool ascending = ((idx & k) == 0);
        
        int i1 = idx;
        int i2 = ixj;
        
        // make sure i1 < i2
        if (i1 > i2) {
            unsigned int tmp = i1;
            i1 = i2;
            i2 = tmp;
        }
        
        // walau ini keliatannya sederhana but it took me 3 hours -_-
        bool should_swap = ascending ? (data[i1] > data[i2]) : (data[i1] < data[i2]);
        
        if (should_swap) {
            int temp = data[i1];
            data[i1] = data[i2];
            data[i2] = temp;
        }
    }
}

void gpu_bitonic_sort(int* data, int n) {
    int *d_data;
    size_t bytes = n * sizeof(int);
    
    // cari nearest power of 2
    int po2 = 1;
    while (po2 < n) po2 <<= 1;
    
    int* h_padded = new int[po2];
    memcpy(h_padded, data, n * sizeof(int));
    for (int i = n; i < po2; i++) h_padded[i] = INT_MAX;
    
    cudaMalloc(&d_data, po2 * sizeof(int));
    cudaMemcpy(d_data, h_padded, po2 * sizeof(int), cudaMemcpyHostToDevice);
    
    int threads = 256;
    int blocks = (po2 / 2 + threads - 1) / threads;
    
    // bitonic sort stages
    for (int k = 2; k <= po2; k <<= 1) {
        for (int j = k >> 1; j > 0; j >>= 1) {
            bitonic_sort_kernel<<<blocks, threads>>>(d_data, j, k, po2);
            cudaDeviceSynchronize();
        }
    }
    
    cudaMemcpy(h_padded, d_data, po2 * sizeof(int), cudaMemcpyDeviceToHost);
    memcpy(data, h_padded, n * sizeof(int));
    
    cudaFree(d_data);
    delete[] h_padded;
}
