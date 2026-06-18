#!/usr/bin/env python3
"""
ParallelBench Python Runner
Auto-run benchmarks dan generate visualisasi.
Bisa dipake tanpa C++ build (pake Python implementations buat demo).

Usage:
    python3 bench_runner.py --quick
    python3 bench_runner.py --all --sizes 100,1000,10000
    python3 bench_runner.py --plot-only --input results.csv
"""

import time
import random
import argparse
import csv
import os
import sys
import json
from datetime import datetime

# sebenernya ini fallback kalo C++ build ga ada
# implementasi python lebih lambat tapi ok buat testing

class Timer:
    def __init__(self):
        self.start = None
    def tick(self):
        self.start = time.perf_counter()
    def tock(self):
        return (time.perf_counter() - self.start) * 1000  # ms

# ---- Algorithm Implementations (Python) ----

def bitonic_sort_py(arr):
    """Bitonic sort in Python - pure implementation, slow but works"""
    n = len(arr)
    # pad to power of 2
    po2 = 1
    while po2 < n:
        po2 <<= 1
    padded = arr + [float('inf')] * (po2 - n)
    
    def _bitonic_merge(a, low, cnt, asc):
        if cnt <= 1:
            return
        k = cnt // 2
        for i in range(low, low + k):
            if asc == (a[i] > a[i + k]):
                a[i], a[i + k] = a[i + k], a[i]
        _bitonic_merge(a, low, k, asc)
        _bitonic_merge(a, low + k, k, asc)
    
    def _sort(a, low, cnt, asc):
        if cnt <= 1:
            return
        k = cnt // 2
        _sort(a, low, k, True)
        _sort(a, low + k, k, False)
        _bitonic_merge(a, low, cnt, asc)
    
    _sort(padded, 0, po2, True)
    return padded[:n]

def matrix_multiply_py(A, B, N):
    """Naive O(N^3) matrix multiply"""
    C = [[0.0] * N for _ in range(N)]
    for i in range(N):
        for k in range(N):
            if A[i][k] != 0:
                for j in range(N):
                    C[i][j] += A[i][k] * B[k][j]
    return C

def prefix_sum_py(arr):
    """Exclusive prefix sum (scan)"""
    result = [0] * len(arr)
    s = 0
    for i in range(len(arr)):
        result[i] = s
        s += arr[i]
    return result

# ---- Benchmark Runner ----

def run_benchmark(algo_name, func, sizes, iterations=3):
    results = []
    print(f"\n[{algo_name}]")
    
    for size in sizes:
        times = []
        for iter_idx in range(iterations + 1):  # +1 buat warmup
            # generate test data
            if algo_name == "matrix":
                A = [[random.random() * 100 for _ in range(size)] for _ in range(size)]
                B = [[random.random() * 100 for _ in range(size)] for _ in range(size)]
            else:
                data = [random.randint(0, 100000) for _ in range(size)]
            
            t = Timer()
            t.tick()
            
            if algo_name == "matrix":
                func(A, B, size)
            elif algo_name == "sorting":
                bitonic_sort_py(data)
            elif algo_name == "prefix":
                prefix_sum_py(data)
            
            elapsed = t.tock()
            
            if iter_idx >= 1:  # skip first (warmup)
                times.append(elapsed)
        
        avg_time = sum(times) / len(times) if times else 0
        results.append((size, avg_time))
        print(f"  n={size:>8}: {avg_time:>10.2f} ms")
    
    return results

def save_results(results, output_path):
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['algorithm', 'variant', 'data_size', 'cpu_time_ms', 'gpu_time_ms', 'speedup'])
        for algo, variant, size, cpu_t in results:
            writer.writerow([algo, variant, size, f"{cpu_t:.4f}", "0", "1.0"])
    print(f"\nResults saved to {output_path}")

def main():
    parser = argparse.ArgumentParser(description='ParallelBench Python Runner')
    parser.add_argument('--quick', action='store_true', help='Run quick benchmark (small sizes)')
    parser.add_argument('--all', action='store_true', help='Run all algorithms')
    parser.add_argument('--sizes', type=str, default='', help='Custom sizes')
    parser.add_argument('--output', type=str, default='../data/benchmark_results_sample.csv')
    parser.add_argument('--plot-only', action='store_true')
    parser.add_argument('--input', type=str, default='', help='Input CSV for plotting')
    args = parser.parse_args()
    
    if args.plot_only:
        from plot_results import plot_from_csv
        plot_from_csv(args.input or args.output)
        return
    
    print("=== ParallelBench Python Runner ===")
    print(f"Started: {datetime.now().isoformat()}")
    
    random.seed(42)
    
    if args.quick:
        sizes = [100, 500, 1000]
    elif args.sizes:
        sizes = [int(s.strip()) for s in args.sizes.split(',')]
    else:
        sizes = [100, 500, 1000, 5000]
    
    all_results = []
    
    all_results.extend([
        ("sorting", "bitonic", s, t)
        for s, t in run_benchmark("sorting", None, sizes)
    ])
    
    all_results.extend([
        ("matrix", "multiply", s, t)
        for s, t in run_benchmark("matrix", matrix_multiply_py, [s for s in sizes if s <= 500])
    ])
    
    all_results.extend([
        ("prefix", "scan", s, t)
        for s, t in run_benchmark("prefix", None, [s for s in sizes if s <= 10000])
    ])
    
    save_results(all_results, args.output)
    
    print("\nDone! Run 'python3 plot_results.py --input {}' untuk liat chart".format(args.output))

if __name__ == '__main__':
    main()
