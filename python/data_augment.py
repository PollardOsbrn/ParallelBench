#!/usr/bin/env python3
"""Generate test data untuk benchmark. Supports various formats."""

import random
import struct
import sys
import os

random.seed(12345)  # reproducible

def gen_random_array(n, lo=0, hi=100000):
    return [random.randint(lo, hi) for _ in range(n)]

def gen_matrix(n):
    return [[random.random() * 100 for _ in range(n)] for _ in range(n)]

def gen_graph_adjacency(n, edge_prob=0.3):
    mat = [[float('inf')] * n for _ in range(n)]
    for i in range(n):
        mat[i][i] = 0
        for j in range(i+1, n):
            if random.random() < edge_prob:
                w = random.randint(1, 100)
                mat[i][j] = w
                mat[j][i] = w
    return mat

if __name__ == '__main__':
    sizes = [100, 500, 1000, 5000, 10000]
    for size in sizes:
        arr = gen_random_array(size)
        print(f"size {size}: first 5 = {arr[:5]}")
    print("\nData generation complete")
