#ifndef KERNELS_H
#define KERNELS_H

// shared CUDA kernel declarations
// yang umum dipake di multiple implementations

// error checking macro - stolen from cuda samples
#define CUDA_CHECK(call) \
    do { \
        cudaError_t err = call; \
        if (err != cudaSuccess) { \
            fprintf(stderr, "CUDA error at %s:%d: %s\n", \
                    __FILE__, __LINE__, cudaGetErrorString(err)); \
            exit(1); \
        } \
    } while(0)

// sometimes this macro causes double evaluation issues
// but for our use case it's fine

#endif
