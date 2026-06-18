#!/bin/bash
# ParallelBuild build script
# Usage: ./scripts/build.sh [release|debug|clean]

set -e

BUILD_TYPE="${1:-release}"
BUILD_DIR="build"

if [ "$BUILD_TYPE" = "clean" ]; then
    echo "Cleaning..."
    rm -rf "$BUILD_DIR" bin obj
    echo "Done."
    exit 0
fi

echo "=== ParallelBench Build ==="
echo "Build type: $BUILD_TYPE"
echo ""

# Detect CUDA
if command -v nvcc &> /dev/null; then
    echo "[✓] CUDA detected: $(nvcc --version | grep release | awk '{print $5}')"
    CUDA_FLAGS="-DENABLE_CUDA=ON"
else
    echo "[!] CUDA not found, building CPU-only"
    CUDA_FLAGS="-DENABLE_CUDA=OFF"
fi

# Detect OpenMP
if echo "" | g++ -fopenmp -dM -E - 2>/dev/null | grep -q "_OPENMP"; then
    echo "[✓] OpenMP supported"
else
    echo "[!] OpenMP not detected"
fi

echo ""

mkdir -p "$BUILD_DIR"
cd "$BUILD_DIR"

if [ "$BUILD_TYPE" = "release" ]; then
    cmake .. -DCMAKE_BUILD_TYPE=Release $CUDA_FLAGS
elif [ "$BUILD_TYPE" = "debug" ]; then
    cmake .. -DCMAKE_BUILD_TYPE=Debug $CUDA_FLAGS
else
    echo "Unknown build type: $BUILD_TYPE"
    echo "Usage: $0 [release|debug|clean]"
    exit 1
fi

make -j$(nproc)
echo ""
echo "Build complete! Binary: ./build/bin/parallelbench"
