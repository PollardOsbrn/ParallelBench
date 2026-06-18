#include "matrix.h"
#include <cuda_runtime.h>

// naive matrix multiply CUDA - not optimized but works
// TODO: pake shared memory untuk ngebut

__global__ void matmul_kernel(const float* A, const float* B, float* C, int N) {
    int row = blockIdx.y * blockDim.y + threadIdx.y;
    int col = blockIdx.x * blockDim.x + threadIdx.x;
    
    if (row < N && col < N) {
        float sum = 0.0f;
        for (int k = 0; k < N; k++) {
            sum += A[row * N + k] * B[k * N + col];
        }
        C[row * N + col] = sum;
    }
}

void gpu_matrix_multiply(const float* A, const float* B, float* C, int N) {
    float *d_A, *d_B, *d_C;
    size_t bytes = N * N * sizeof(float);
    
    cudaMalloc(&d_A, bytes);
    cudaMalloc(&d_B, bytes);
    cudaMalloc(&d_C, bytes);
    
    cudaMemcpy(d_A, A, bytes, cudaMemcpyHostToDevice);
    cudaMemcpy(d_B, B, bytes, cudaMemcpyHostToDevice);
    
    dim3 block_size(16, 16);
    dim3 grid_size((N + 15) / 16, (N + 15) / 16);
    
    // kalo pake 32x32 block malah error kadang2, 16x16 lebih safe
    matmul_kernel<<<grid_size, block_size>>>(d_A, d_B, d_C, N);
    cudaDeviceSynchronize();
    
    cudaMemcpy(C, d_C, bytes, cudaMemcpyDeviceToHost);
    
    cudaFree(d_A);
    cudaFree(d_B);
    cudaFree(d_C);
}
