cmake_minimum_required(VERSION 3.18)
project(ParallelBench VERSION 1.2.0 LANGUAGES CXX C)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

# Options
option(ENABLE_CUDA "Enable CUDA GPU support" ON)
option(ENABLE_OPENMP "Enable OpenMP parallel CPU" ON)

# Dependencies
find_package(OpenMP QUIET)
if(ENABLE_OPENMP AND OpenMP_CXX_FOUND)
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} ${OpenMP_CXX_FLAGS}")
    add_definitions(-DUSE_OPENMP)
    message(STATUS "OpenMP enabled")
else()
    message(WARNING "OpenMP not found, falling back to serial")
endif()

# CUDA
if(ENABLE_CUDA)
    enable_language(CUDA)
    find_package(CUDA QUIET)
    if(CUDA_FOUND)
        set(CUDA_NVCC_FLAGS ${CUDA_NVCC_FLAGS} -arch=sm_61)
        add_definitions(-DUSE_CUDA)
        message(STATUS "CUDA enabled, arch=sm_61")
    else()
        message(WARNING "CUDA not found, build without GPU support")
    endif()
endif()

# Include directories
include_directories(${CMAKE_SOURCE_DIR}/include)

# Source files - CPU
set(CPU_SOURCES
    src/main.cpp
    src/cpu/sorting.cpp
    src/cpu/matrix.cpp
    src/cpu/image_proc.cpp
)

# Source files - GPU (if CUDA)
set(GPU_SOURCES
    src/gpu/sorting.cu
    src/gpu/matrix.cu
    src/gpu/image_proc.cu
)

# Build target
if(ENABLE_CUDA AND CUDA_FOUND)
    cuda_add_executable(parallelbench ${CPU_SOURCES} ${GPU_SOURCES})
else()
    add_executable(parallelbench ${CPU_SOURCES})
endif()

target_link_libraries(parallelbench PRIVATE ${OpenMP_CXX_LIBRARIES})

# Testing
enable_testing()
add_executable(test_sorting tests/test_sorting.cpp)
add_test(NAME SortingTest COMMAND test_sorting)
