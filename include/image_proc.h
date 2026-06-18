#ifndef IMAGE_PROC_H
#define IMAGE_PROC_H

// image convolution & processing
void cpu_image_blur(const unsigned char* input, unsigned char* output,
                     int width, int height, int kernel_size);

#ifdef USE_CUDA
void gpu_image_blur(const unsigned char* input, unsigned char* output,
                     int width, int height, int kernel_size);
#endif

#endif
