#ifndef MATRIX_H
#define MATRIX_H

void cpu_matrix_multiply(const float* A, const float* B, float* C, int N);

#ifdef USE_CUDA
void gpu_matrix_multiply(const float* A, const float* B, float* C, int N);
#endif

#endif
