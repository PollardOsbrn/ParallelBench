#ifndef SORTING_H
#define SORTING_H

// bitonic sort - bagus buat GPU karena divide and conquer
void cpu_bitonic_sort(int* data, int n);

#ifdef USE_CUDA
void gpu_bitonic_sort(int* data, int n);
#endif

#endif
