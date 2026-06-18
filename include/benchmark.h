#ifndef BENCHMARK_H
#define BENCHMARK_H

#include <string>
#include <vector>
#include <fstream>
#include <iostream>
#include <algorithm>

// Simple CSV-based benchmark reporter
struct BenchResult {
    std::string algorithm;
    std::string variant;
    int data_size;
    double cpu_time_ms;    // -1 if not available
    double gpu_time_ms;    // -1 if not available
};

class BenchmarkReporter {
    std::vector<BenchResult> results;
    std::vector<std::string> active_algos;
    std::string output_dir;
    bool all_algos = false;
    
public:
    BenchmarkReporter(const std::string& path = "./results") : output_dir(path) {}
    
    void set_algorithms(const std::vector<std::string>& algos) {
        active_algos = algos;
        all_algos = std::find(algos.begin(), algos.end(), "all") != algos.end();
    }
    
    bool should_run(const std::string& algo) {
        if (all_algos) return true;
        return std::find(active_algos.begin(), active_algos.end(), algo) != active_algos.end();
    }
    
    void add_result(const std::string& algo, const std::string& variant,
                    int size, double cpu, double gpu) {
        results.push_back({algo, variant, size, cpu, gpu});
    }
    
    void finalize() {
        // Output CSV
        std::string path = output_dir + "/benchmark_results.csv";
        std::ofstream f(path);
        if (!f.is_open()) {
            std::cerr << "ERROR: Can't write to " << path << "\n";
            return;
        }
        
        f << "algorithm,variant,data_size,cpu_time_ms,gpu_time_ms,speedup\n";
        for (auto& r : results) {
            double speedup = (r.cpu_time_ms > 0 && r.gpu_time_ms > 0) 
                           ? r.cpu_time_ms / r.gpu_time_ms : 0;
            f << r.algorithm << "," << r.variant << "," << r.data_size << ","
              << r.cpu_time_ms << "," << r.gpu_time_ms << "," << speedup << "\n";
        }
        f.close();
        std::cout << "Saved " << results.size() << " results to " << path << "\n";
    }
};

#endif
