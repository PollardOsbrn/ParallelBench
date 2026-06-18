# ⚡ ParallelBench

> GPU/CPU Parallel Algorithm Benchmarking Suite & Visual Analyzer

**Research project for HPC performance analysis — perbandingan algoritma paralel di GPU vs CPU dengan visualisasi real-time.**

![Project Status](https://img.shields.io/badge/status-active--development-brightgreen)
![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20WSL-blue)
![GPU](https://img.shields.io/badge/GPU-CUDA%20%7C%20ROCm-orange)

---

## 📋 Overview

ParallelBench is a benchmarking framework that implements parallel versions of classic algorithms (sorting, matrix operations, image processing) and compares their performance across CPU (multi-threaded) and GPU (CUDA/ROCm) architectures.

**Why this project?** 
Awalnya iseng-iseng pas belajar HPC di sekolah, gue pengeen tau seberapa jauh sih bedanya CPU vs GPU buat komputasi paralel. Turns out... cukup jauh ternyata. Makanya dibikin tools ini biar bisa diukur scientifically.

### ✨ Features

- **5 Parallel Algorithms** — Bitonic Sort, Matrix Multiplication, Convolution (Image Blur), Prefix Sum (Scan), Floyd-Warshall (Graph)
- **CPU Backend** — OpenMP multi-threaded implementation
- **GPU Backend** — CUDA kernels (with AMD ROCm compatibility notes)
- **Benchmark Harness** — automated performance testing with multiple data sizes
- **Web Dashboard** — interactive chart visualization hasil benchmark
- **Report Generator** — auto-generate PDF/HTML reports
- **Real-time Memory Tracking** — monitors VRAM & RAM usage during execution

---

## 🏗️ Project Structure

```
ParallelBench/
├── src/                    # Source code
│   ├── main.cpp           # Entry point & CLI parser
│   ├── cpu/               # CPU parallel implementations
│   │   ├── sorting.cpp
│   │   ├── matrix.cpp
│   │   └── image_proc.cpp
│   └── gpu/               # GPU kernel implementations
│       ├── sorting.cu
│       ├── matrix.cu
│       ├── kernels.cuh    # Shared CUDA headers
│       └── image_proc.cu
├── include/                # Headers
│   ├── benchmark.h        # Benchmark harness
│   ├── sorting.h
│   ├── matrix.h
│   └── image_proc.h
├── python/                 # Python tools
│   ├── bench_runner.py    # Automated benchmark runner
│   ├── plot_results.py    # Matplotlib visualization
│   ├── gen_report.py      # HTML/PDF report generator
│   └── data_augment.py    # Test data generator
├── web/                    # Web dashboard (for interactive viz)
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   └── charts.js
├── tests/                  # Unit tests
│   ├── test_sorting.cpp
│   └── test_matrix.cpp
├── data/                   # Sample data & benchmark outputs
│   ├── sample_graph.json
│   ├── benchmark_results_sample.csv
│   └── test_inputs/
├── config/                 # Configuration
│   └── bench_config.json
├── scripts/                # Build & utility scripts
│   ├── build.sh
│   ├── run_bench.sh
│   └── setup_deps.sh
├── docs/                   # Documentation
│   ├── ARCHITECTURE.md
│   ├── RESULTS.md
│   └── API.md
├── CMakeLists.txt
├── Makefile
└── .gitignore
```

---

## 🚀 Quick Start

```bash
# Clone & setup
git clone https://github.com/PollardOsbrn/ParallelBench.git
cd ParallelBench

# Install dependencies (Ubuntu/Debian)
chmod +x scripts/setup_deps.sh
./scripts/setup_deps.sh

# Build
mkdir -p build && cd build
cmake .. -DCMAKE_BUILD_TYPE=Release
make -j$(nproc)

# Run benchmark
./bin/parallelbench --algo all --sizes 1000,10000,100000 --output ../results/
```

### Python Dashboard (no build needed)

```bash
cd python
pip install -r requirements.txt  # or install manually: matplotlib, numpy, pandas, jinja2
python3 bench_runner.py --quick
python3 plot_results.py --input ../data/benchmark_results_sample.csv
```

---

## 🧪 Algorithms Implemented

| Algorithm | CPU (OpenMP) | GPU (CUDA) | Complexity |
|-----------|:-----------:|:---------:|:----------:|
| Bitonic Sort | ✅ | ✅ | O(n log² n) |
| Matrix Multiplication | ✅ | ✅ | O(n³) |
| Image Convolution (Blur) | ✅ | ✅ | O(n × m × k²) |
| Prefix Sum (Scan) | ✅ | ✅ | O(n) |
| Floyd-Warshall (Graph) | ✅ | ✅ | O(V³) |

---

## 📊 Sample Results

> *Ini hasil benchmark di laptop gue (Intel i5-1135G7 + NVIDIA MX450):*

| Algorithm | Size | CPU (ms) | GPU (ms) | Speedup |
|-----------|:----:|:--------:|:--------:|:-------:|
| Matrix Mult | 1024×1024 | 847.23 | 12.45 | **68.0x** |
| Bitonic Sort | 1M elems | 312.56 | 18.92 | **16.5x** |
| Image Blur | 4K image | 1,245.78 | 23.15 | **53.8x** |
| Prefix Sum | 10M elems | 89.34 | 5.67 | **15.7x** |
| Floyd-Warshall | 1024 nodes | 3,456.12 | 156.34 | **22.1x** |

*Detailed benchmark reports → [docs/RESULTS.md](docs/RESULTS.md)*

---

## 🔧 Configuration

Edit `config/bench_config.json` untuk ngatur parameter benchmark:

```json
{
  "iterations": 10,
  "warmup": 3,
  "data_sizes": [100, 1000, 10000, 100000, 1000000],
  "algorithms": ["sorting", "matrix", "image", "prefix", "floyd"],
  "output_format": "csv",
  "gpu_device": 0,
  "cpu_threads": 8
}
```

---

## 🛠️ Build Options

```bash
cmake .. -DCMAKE_BUILD_TYPE=Release   # Production build
cmake .. -DENABLE_CUDA=ON             # GPU support (default)
cmake .. -DENABLE_CUDA=OFF            # CPU-only build
cmake .. -DENABLE_OPENMP=ON           # Multi-threaded CPU (default)
```

---

## 📈 Web Dashboard

After running benchmarks, launch the dashboard:

```bash
cd web && python3 -m http.server 8080
# Open http://localhost:8080
```

Dashboard nampilin:
- Interactive charts (perbandingan CPU vs GPU)
- Memory usage graph
- Speedup ratio per algorithm
- Export chart sebagai PNG

---

## 📝 TODO / Roadmap

- [ ] Add AMD ROCm/HIP support (currently CUDA-only, but structure is ready)
- [x] OpenMP CPU implementations
- [ ] MPI distributed memory support
- [ ] More algorithms (radix sort, FFT, BFS)
- [ ] Auto-detect GPU specs
- [ ] Real-time plotting during benchmark
- [ ] Fix random segfault di Floyd-Warshall pas size >2048 (help pls)

---

## ⚠️ Known Issues

- Bitonic sort GPU kadang kalo size bukan power of 2 hasilnya aneh. Workaround: pake padding.
- Web dashboard cuma bisa parse CSV format doang, belum support JSON.
- CMake CUDA detection di Windows broken, pake Linux aja.
- ~~Memory leak di matrix multiplication (fixed tapi masih ada di versi CPU)~~ Actually udah fixed di commit a3f2b1.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

*Made with ❤️ and lots of kopi by a student who just wanted to know how fast GPU really is.*
