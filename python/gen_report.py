#!/usr/bin/env python3
"""
ParallelBench Report Generator
Generate HTML report dari hasil benchmark.
"""

import csv
import os
import sys
from datetime import datetime

def generate_html(csv_path, output_path='benchmark_report.html'):
    if not os.path.exists(csv_path):
        print(f"ERROR: {csv_path} not found")
        return
    
    # baca CSV
    rows = []
    with open(csv_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    
    algos = {}
    for row in rows:
        algo = row['algorithm']
        if algo not in algos:
            algos[algo] = []
        algos[algo].append(row)
    
    # Build HTML
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ParallelBench Report - {datetime.now().strftime('%Y-%m-%d')}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
               background: #0f0f1a; color: #e0e0e0; line-height: 1.6; }}
        .container {{ max-width: 1000px; margin: 0 auto; padding: 2rem; }}
        h1 {{ color: #6C63FF; margin-bottom: 0.5rem; }}
        h2 {{ color: #FF6B6B; margin: 2rem 0 1rem; border-bottom: 1px solid #333; padding-bottom: 0.5rem; }}
        table {{ width: 100%; border-collapse: collapse; margin: 1rem 0; }}
        th, td {{ padding: 0.75rem 1rem; text-align: left; border-bottom: 1px solid #222; }}
        th {{ background: #1a1a2e; color: #6C63FF; font-weight: 600; }}
        tr:hover {{ background: #1a1a2e; }}
        .speedup-good {{ color: #2ECC71; font-weight: bold; }}
        .speedup-ok {{ color: #F39C12; }}
        .speedup-bad {{ color: #E74C3C; }}
        .summary {{ background: #1a1a2e; padding: 1.5rem; border-radius: 8px; margin: 1rem 0; }}
        .stat {{ display: inline-block; margin: 0.5rem 1rem 0.5rem 0; }}
        .stat-value {{ font-size: 1.8rem; font-weight: bold; color: #6C63FF; }}
        .stat-label {{ font-size: 0.8rem; color: #888; }}
        .footer {{ margin-top: 3rem; padding-top: 1rem; border-top: 1px solid #333; color: #666; font-size: 0.9rem; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>⚡ ParallelBench Report</h1>
        <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')} | Source: {os.path.basename(csv_path)}</p>
        
        <div class="summary">
'''
    
    # Summary stats
    total_tests = len(rows)
    best_speedup = max(rows, key=lambda r: float(r['speedup']))
    
    html += f'''
            <div class="stat"><div class="stat-value">{total_tests}</div><div class="stat-label">Tests</div></div>
            <div class="stat"><div class="stat-value">{len(algos)}</div><div class="stat-label">Algorithms</div></div>
            <div class="stat"><div class="stat-value">{best_speedup['speedup']}x</div><div class="stat-label">Best Speedup</div></div>
        </div>
'''
    
    # Per algorithm tables
    for algo, items in sorted(algos.items()):
        html += f'<h2>{algo.title()}</h2>\n'
        html += '<table>\n<tr><th>Variant</th><th>Data Size</th><th>CPU (ms)</th><th>GPU (ms)</th><th>Speedup</th></tr>\n'
        
        for item in sorted(items, key=lambda x: int(x['data_size'])):
            speedup = float(item['speedup'])
            css = 'speedup-good' if speedup > 20 else ('speedup-ok' if speedup > 5 else 'speedup-bad')
            html += f'''<tr>
                <td>{item['variant']}</td>
                <td>{int(item['data_size']):,}</td>
                <td>{float(item['cpu_time_ms']):.2f}</td>
                <td>{float(item['gpu_time_ms']):.2f}</td>
                <td class="{css}">{speedup:.1f}x</td>
            </tr>\n'''
        
        html += '</table>\n'
    
    html += '''
        <div class="footer">
            <p>ParallelBench - GPU/CPU Parallel Algorithm Benchmarking Suite</p>
            <p>Built with ❤️ for HPC research</p>
        </div>
    </div>
</body>
</html>'''
    
    with open(output_path, 'w') as f:
        f.write(html)
    
    print(f"Report generated: {output_path}")

if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else '../data/benchmark_results_sample.csv'
    out = sys.argv[2] if len(sys.argv) > 2 else 'benchmark_report.html'
    generate_html(path, out)
