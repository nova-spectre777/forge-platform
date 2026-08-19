#include "forge/json.hpp"
#include "forge/scanner.hpp"
#include <iostream>
int main(int argc, char** argv) {
    try {
        if (argc < 2) { std::cerr << "usage: forge-scan <repository>\n"; return 2; }
        forge::Scanner scanner;
        std::cout << forge::to_json(scanner.scan(argv[1])) << "\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "forge-scan: " << e.what() << "\n";
        return 1;
    }
}
