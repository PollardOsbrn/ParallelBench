#include "image_proc.h"
#include <cuda_runtime.h>

__global__ void blur_kernel(const unsigned char* input, unsigned char* output,
                             int width, int height, int kernel_size) {
    int x = blockIdx.x * blockDim.x + threadIdx.x;
    int y = blockIdx.y * blockDim.y + threadIdx.y;
    int half = kernel_size / 2;
    
    if (x < width && y < height) {
        int sum_r = 0, sum_g = 0, sum_b = 0;
        int count = 0;
        
        for (int ky = -half; ky <= half; ky++) {
            for (int kx = -half; kx <= half; kx++) {
                int px = x + kx;
                int py = y + ky;
                if (px >= 0 && px < width && py >= 0 && py < height) {
                    int idx = (py * width + px) * 3;
                    sum_r += input[idx];
                    sum_g += input[idx + 1];
                    sum_b += input[idx + 2];
                    count++;
                }
            }
        }
        
        int idx = (y * width + x) * 3;
        output[idx] = sum_r / count;
        output[idx + 1] = sum_g / count;
        output[idx + 2] = sum_b / count;
    }
}

void gpu_image_blur(const unsigned char* input, unsigned char* output,
                     int width, int height, int kernel_size) {
    unsigned char *d_in, *d_out;
    size_t bytes = width * height * 3;
    
    cudaMalloc(&d_in, bytes);
    cudaMalloc(&d_out, bytes);
    cudaMemcpy(d_in, input, bytes, cudaMemcpyHostToDevice);
    
    dim3 block(32, 32);
    dim3 grid((width + 31) / 32, (height + 31) / 32);
    
    blur_kernel<<<grid, block>>>(d_in, d_out, width, height, kernel_size);
    cudaDeviceSynchronize();
    
    cudaMemcpy(output, d_out, bytes, cudaMemcpyDeviceToHost);
    
    cudaFree(d_in);
    cudaFree(d_out);
}
