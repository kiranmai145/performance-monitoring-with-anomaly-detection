#include <iostream>
#include <fstream>
#include <random>
#include <chrono>
#include <thread>
#include <string>

int main() {
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_real_distribution<> dis_cpu(10.0, 80.0);
    std::uniform_real_distribution<> dis_mem(20.0, 90.0);
    std::uniform_real_distribution<> dis_resp(50.0, 500.0);
    std::uniform_int_distribution<> dis_prod(1, 100);
    
    std::ofstream log("data/raw_metrics.log", std::ios::app);
    if (!log) {
        std::cerr << "Error opening log file." << std::endl;
        return 1;
    }
    
    auto now = std::chrono::system_clock::now();
    auto timestamp = std::chrono::duration_cast<std::chrono::seconds>(now.time_since_epoch()).count();
    
    for (int i = 0; i < 100; ++i) {  // Generate 100 samples
        double cpu = dis_cpu(gen);
        double mem = dis_mem(gen);
        double resp = dis_resp(gen);
        int prod = dis_prod(gen);
        
        // Occasional anomaly
        if (rand() % 50 == 0) {  // 2% chance
            cpu += (rand() % 2 ? 30 : -20);
            resp += 200;
        }
        
        log << timestamp + i << "," << "product_" << prod << "," << cpu << "," << mem << "," << resp << std::endl;
        std::cout << "Generated: product_" << prod << " CPU:" << cpu << " Mem:" << mem << " Resp:" << resp << std::endl;
        
        std::this_thread::sleep_for(std::chrono::milliseconds(100));  // Simulate real-time
    }
    
    log.close();
    return 0;
}