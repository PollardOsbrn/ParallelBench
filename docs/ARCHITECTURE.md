# ParallelBench Architecture

## Overview

ParallelBench consists of several layers:

1. **CLI/Entry Point** (`src/main.cpp`) — Parses command-line arguments, orchestrates benchmark runs
2. **Algorithm Implementations** (`src/cpu/`, `src/gpu/`) — Core algorithms in CPU (OpenMP) and GPU (CUDA) versions
3. **Benchmark Harness** (`include/benchmark.h`) — Timing, CSV output, iteration control
4. **Python Tools** (`python/`) — Data generation, visualization, report generation
5. **Web Dashboard** (`web/`) — Interactive Chart.js visualization

## Data Flow

```
User Input (CLI) → Benchmark Config → Algorithm Runner
                                      ↓
                              CSV Results File
                                      ↓
                        Python Plotting / Web Dashboard
```

## Key Design Decisions

- **Bitonic sort** instead of quicksort/mergesort — easier to parallelize on GPU
- **Box blur** for image processing — simple convolution kernel, good for GPU
- **CSV output** — portable, easy to parse (Python, JS, Excel)
- **Log scale on charts** — GPU vs CPU times can differ by 100x+

## Module Dependencies

```
main.cpp
  ├── benchmark.h
  ├── sorting.h → cpu/sorting.cpp, gpu/sorting.cu
  ├── matrix.h → cpu/matrix.cpp, gpu/matrix.cu
  ├── image_proc.h → cpu/image_proc.cpp, gpu/image_proc.cu
  └── (prefix, floyd — planned)
```
