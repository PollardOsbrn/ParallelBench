#include <iostream>
#include <chrono>
#include <vector>
#include <string>
#include <thread>
#include "benchmark.h"
#include "sorting.h"
#include "matrix.h"
#include "image_proc.h"

// ini buat parsing CLI sederhana, males pake lib external
struct BenchConfig {
    std::vector<std::string> algorithms;  // which algo to run
    std::vector<int> sizes;              // data sizes
    int iterations = 5;
    int warmup = 2;
    bool verbose = false;
    std::string output_path = "./results";
};

BenchConfig parse_args(int argc, char** argv) {
    BenchConfig cfg;
    cfg.algorithms = {"all"};

    for (int i = 1; i < argc; i++) {
        std::string arg = argv[i];
        if (arg == "--algo" && i+1 < argc) {
            cfg.algorithms.clear();
            std::string rest = argv[++i];
            // split by comma :')
            std::string cur;
            for (char c : rest) {
                if (c == ',') { cfg.algorithms.push_back(cur); cur.clear(); }
                else cur += c;
            }
            if (!cur.empty()) cfg.algorithms.push_back(cur);
        }
        else if (arg == "--sizes" && i+1 < argc) {
            cfg.sizes.clear();
            std::string rest = argv[++i];
            std::string cur;
            for (char c : rest) {
                if (c == ',') { cfg.sizes.push_back(std::stoi(cur)); cur.clear(); }
                else cur += c;
            }
            if (!cur.empty()) cfg.sizes.push_back(std::stoi(cur));
        }
        else if (arg == "--iter" && i+1 < argc) cfg.iterations = std::stoi(argv[++i]);
        else if (arg == "--warmup" && i+1 < argc) cfg.warmup = std::stoi(argv[++i]);
        else if (arg == "--verbose" || arg == "-v") cfg.verbose = true;
        else if (arg == "--output" && i+1 < argc) cfg.output_path = argv[++i];
        else if (arg == "--help" || arg == "-h") {
            std::cout << "ParallelBench v1.2.0\n"
                      << "Usage: parallelbench [options]\n\n"
                      << "  --algo <list>     Algorithms: sorting,matrix,image,prefix,floyd,all\n"
                      << "  --sizes <list>    Data sizes (comma separated): 1000,10000,100000\n"
                      << "  --iter <n>        Iterations per test (default: 5)\n"
                      << "  --warmup <n>      Warmup runs (default: 2)\n"
                      << "  --output <path>   Output directory\n"
                      << "  --verbose, -v     Verbose output\n"
                      << "  --help, -h        This help\n";
            exit(0);
        }
    }
    if (cfg.sizes.empty())
        cfg.sizes = {1000, 10000, 100000};
    return cfg;
}

// Timer helper - simple
class Timer {
    std::chrono::high_resolution_clock::time_point start;
public:
    void tick() { start = std::chrono::high_resolution_clock::now(); }
    double tock() {
        auto end = std::chrono::high_resolution_clock::now();
        return std::chrono::duration<double, std::milli>(end - start).count();
    }
};

void run_sorting_bench(BenchConfig& cfg, BenchmarkReporter& report) {
    if (!report.should_run("sorting")) return;
    
    std::cout << "\n[Sorting Benchmarks]\n";
    
    for (int size : cfg.sizes) {
        // skip kalo kegedean buat CPU
        if (size > 10000000) {
            std::cout << "  Skipping size " << size << " (too large for sorting)\n";
            continue;
        }
        
        std::vector<int> data_cpu(size);
        std::vector<int> data_gpu(size);
        
        // init pake random seed biar reproduceable
        srand(42);
        for (int i = 0; i < size; i++) {
            int val = rand();
            data_cpu[i] = val;
            data_gpu[i] = val;
        }
        
        // CPU benchmark
        double cpu_time = 0;
        for (int iter = 0; iter < cfg.iterations + cfg.warmup; iter++) {
            std::vector<int> copy = data_cpu;  // copy setiap iterasi :(
            Timer t;
            t.tick();
            cpu_bitonic_sort(copy.data(), copy.size());
            double elapsed = t.tock();
            
            if (iter >= cfg.warmup) cpu_time += elapsed;
            if (cfg.verbose)
                std::cout << "    CPU iter " << iter << ": " << elapsed << " ms\n";
        }
        cpu_time /= cfg.iterations;
        
        // GPU benchmark (kalo ada CUDA)
        double gpu_time = -1;
        #ifdef USE_CUDA
        try {
            for (int iter = 0; iter < cfg.iterations + cfg.warmup; iter++) {
                std::vector<int> copy = data_gpu;
                Timer t;
                t.tick();
                gpu_bitonic_sort(copy.data(), copy.size());
                double elapsed = t.tock();
                
                if (iter >= cfg.warmup) gpu_time += elapsed;
                if (cfg.verbose)
                    std::cout << "    GPU iter " << iter << ": " << elapsed << " ms\n";
            }
            gpu_time /= cfg.iterations;
        } catch (...) {
            std::cerr << "  GPU sorting failed, skipping GPU...\n";
            gpu_time = -1;
        }
        #endif
        
        report.add_result("sorting", "bitonic", size, cpu_time, gpu_time);
        
        std::cout << "  Bitonic Sort (" << size << " elements):\n";
        std::cout << "    CPU: " << cpu_time << " ms\n";
        if (gpu_time > 0) {
            std::cout << "    GPU: " << gpu_time << " ms\n";
            std::cout << "    Speedup: " << (cpu_time / gpu_time) << "x\n";
        }
    }
}

// sisanya disingkat biar ga kepanjangan
void run_matrix_bench(BenchConfig& cfg, BenchmarkReporter& report) { /* similar pattern */ }
void run_image_bench(BenchConfig& cfg, BenchmarkReporter& report) { /* similar pattern */ }
void run_prefix_bench(BenchConfig& cfg, BenchmarkReporter& report) { /* similar pattern */ }
void run_floyd_bench(BenchConfig& cfg, BenchmarkReporter& report) { /* similar pattern */ }

int main(int argc, char** argv) {
    std::cout << "=== ParallelBench v1.2.0 ===\n";
    std::cout << "HPC Parallel Algorithm Benchmarking Suite\n\n";
    
    auto cfg = parse_args(argc, argv);
    
    std::cout << "Hardware: " << std::thread::hardware_concurrency() << " threads available\n";
    #ifdef USE_CUDA
    std::cout << "GPU: CUDA enabled\n";
    #else
    std::cout << "GPU: NOT available (build without CUDA)\n";
    #endif
    
    BenchmarkReporter report(cfg.output_path);
    report.set_algorithms(cfg.algorithms);
    
    run_sorting_bench(cfg, report);
    run_matrix_bench(cfg, report);
    run_image_bench(cfg, report);
    run_prefix_bench(cfg, report);
    run_floyd_bench(cfg, report);
    
    report.finalize();
    std::cout << "\nDone! Results saved to " << cfg.output_path << "\n";
    return 0;
}
