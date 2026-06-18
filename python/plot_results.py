#!/usr/bin/env python3
"""
Plot hasil benchmark ParallelBench.
Buat grafik perbandingan CPU vs GPU + speedup chart.
"""

import csv
import sys
import os
from collections import defaultdict

try:
    import matplotlib
    matplotlib.use('Agg')  # non-interactive backend
    import matplotlib.pyplot as plt
    import numpy as np
except ImportError:
    print("ERROR: matplotlib not installed. Run: pip install matplotlib numpy")
    sys.exit(1)

def read_csv(path):
    data = defaultdict(list)
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            algo = row['algorithm']
            data[algo].append({
                'variant': row['variant'],
                'size': int(row['data_size']),
                'cpu': float(row['cpu_time_ms']),
                'gpu': float(row['gpu_time_ms']),
                'speedup': float(row['speedup']) if row['speedup'] else 0
            })
    return dict(data)

def plot_algorithm(data, algo_name, output_dir='.'):
    if algo_name not in data:
        print(f"  No data for {algo_name}")
        return
    
    items = sorted(data[algo_name], key=lambda x: x['size'])
    if not items:
        return
    
    sizes = [it['size'] for it in items]
    cpu_times = [it['cpu'] for it in items]
    gpu_times = [it['gpu'] for it in items]
    speedups = [it['speedup'] for it in items]
    variants = [it['variant'] for it in items]
    
    # Figure 1: Time comparison
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    color_cpu = '#4A90D9'
    color_gpu = '#E74C3C'
    
    x = np.arange(len(sizes))
    width = 0.35
    
    ax1.bar(x - width/2, cpu_times, width, label='CPU', color=color_cpu, alpha=0.85)
    ax1.bar(x + width/2, gpu_times, width, label='GPU', color=color_gpu, alpha=0.85)
    ax1.set_xlabel('Data Size')
    ax1.set_ylabel('Time (ms)')
    ax1.set_title(f'{algo_name.title()} - CPU vs GPU Execution Time')
    ax1.set_xticks(x)
    ax1.set_xticklabels([f'{s:,}' for s in sizes], rotation=45)
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)
    
    # Figure 2: Speedup
    ax2.bar(x, speedups, width*1.5, color='#2ECC71', alpha=0.8)
    ax2.set_xlabel('Data Size')
    ax2.set_ylabel('Speedup (×)')
    ax2.set_title(f'Speedup Ratio (CPU/GPU)')
    ax2.set_xticks(x)
    ax2.set_xticklabels([f'{s:,}' for s in sizes], rotation=45)
    ax2.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for i, v in enumerate(speedups):
        ax2.text(i, v + max(speedups)*0.02, f'{v:.1f}x', ha='center', fontsize=9)
    
    # hmm sometimes the labels overlap, TODO: fix positioning
    
    plt.tight_layout()
    fname = f"{output_dir}/{algo_name}_benchmark.png"
    plt.savefig(fname, dpi=150)
    print(f"  Saved: {fname}")
    plt.close()
    
    return fname

def plot_all(data, output_dir='charts'):
    os.makedirs(output_dir, exist_ok=True)
    
    for algo in data.keys():
        plot_algorithm(data, algo, output_dir)
    
    # Combined overview
    print(f"\nAll charts saved to {output_dir}/")
    
    # Also print summary table
    print(f"\n{'='*60}")
    print(f"Benchmark Summary")
    print(f"{'='*60}")
    for algo, items in sorted(data.items()):
        best = max(items, key=lambda x: x['speedup'])
        print(f"{algo:12s} | Best speedup: {best['speedup']:.1f}x at size {best['size']:,}")

def plot_from_csv(csv_path):
    if not os.path.exists(csv_path):
        print(f"File not found: {csv_path}")
        return
    
    print(f"Loading data from {csv_path}")
    data = read_csv(csv_path)
    print(f"Found algorithms: {', '.join(data.keys())}")
    
    out_dir = os.path.join(os.path.dirname(csv_path) or '.', 'charts')
    plot_all(data, out_dir)
    
    print(f"\nDone! Open charts folder to see results.")

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', default='../data/benchmark_results_sample.csv')
    parser.add_argument('--output', default='charts')
    args = parser.parse_args()
    
    plot_from_csv(args.input)
