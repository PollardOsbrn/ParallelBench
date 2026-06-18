#include "image_proc.h"
#include <omp.h>
#include <cstring>
#include <algorithm>

void cpu_image_blur(const unsigned char* input, unsigned char* output,
                     int width, int height, int kernel_size) {
    int half = kernel_size / 2;
    
    #pragma omp parallel for collapse(2)
    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            int sum_r = 0, sum_g = 0, sum_b = 0;
            int count = 0;
            
            // box blur - simple averaging
            for (int ky = -half; ky <= half; ky++) {
                for (int kx = -half; kx <= half; kx++) {
                    int px = std::max(0, std::min(width - 1, x + kx));
                    int py = std::max(0, std::min(height - 1, y + ky));
                    int idx = (py * width + px) * 3;
                    sum_r += input[idx];
                    sum_g += input[idx + 1];
                    sum_b += input[idx + 2];
                    count++;
                }
            }
            
            int idx = (y * width + x) * 3;
            output[idx] = sum_r / count;
            output[idx + 1] = sum_g / count;
            output[idx + 2] = sum_b / count;
        }
    }
}
