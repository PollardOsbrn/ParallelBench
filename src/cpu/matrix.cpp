#include "matrix.h"
#include <omp.h>

void cpu_matrix_multiply(const float* A, const float* B, float* C, int N) {
    // yang ini pake OpenMP biar cepet
    // blocking biar cache friendly (walaupun masih bisa dioptimasi lagi)
    int block_size = 32;
    
    #pragma omp parallel for collapse(3)
    for (int i = 0; i < N; i += block_size) {
        for (int j = 0; j < N; j += block_size) {
            for (int k = 0; k < N; k += block_size) {
                // block multiply
                for (int ii = i; ii < std::min(i + block_size, N); ii++) {
                    for (int jj = j; jj < std::min(j + block_size, N); jj++) {
                        float sum = 0.0f;
                        for (int kk = k; kk < std::min(k + block_size, N); kk++) {
                            sum += A[ii * N + kk] * B[kk * N + jj];
                        }
                        #pragma omp atomic
                        C[ii * N + jj] += sum;
                    }
                }
            }
        }
    }
}
