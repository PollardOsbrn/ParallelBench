#!/bin/bash
# ParallelBench quick run script
# Jalankan benchmark dan generate report

set -e

BIN="./build/bin/parallelbench"
PYTHON_DIR="./python"
OUTPUT_DIR="./results"

mkdir -p "$OUTPUT_DIR"

echo "=== ParallelBench Runner ==="
echo ""

# Check if binary exists
if [ -f "$BIN" ]; then
    echo "[C++ Binary] Running benchmarks..."
    $BIN --algo all --sizes 1000,10000,100000 --iter 5 --output "$OUTPUT_DIR" -v
elif command -v python3 &> /dev/null; then
    echo "[Python] C++ binary not found, using Python fallback..."
    python3 "$PYTHON_DIR/bench_runner.py" --all --sizes 100,500,1000 --output "$OUTPUT_DIR/benchmark_results.csv"
else
    echo "ERROR: Neither binary nor Python available!"
    exit 1
fi

echo ""
echo "[Charts] Generating visualization..."
python3 "$PYTHON_DIR/plot_results.py" --input "$OUTPUT_DIR/benchmark_results.csv" --output "$OUTPUT_DIR/charts" 2>/dev/null || echo "  (install matplotlib for charts)"

echo ""
echo "[Report] Generating HTML report..."
python3 "$PYTHON_DIR/gen_report.py" "$OUTPUT_DIR/benchmark_results.csv" "$OUTPUT_DIR/report.html" 2>/dev/null

echo ""
echo "=== All done! ==="
echo "Results: $OUTPUT_DIR/benchmark_results.csv"
echo "Charts:  $OUTPUT_DIR/charts/"
echo "Report:  $OUTPUT_DIR/report.html"
