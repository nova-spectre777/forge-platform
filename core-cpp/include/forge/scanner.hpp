#pragma once
#include <cstdint>
#include <filesystem>
#include <map>
#include <string>
#include <vector>

namespace forge {
struct Manifest {
    std::string root;
    std::uint64_t files{0};
    std::uint64_t directories{0};
    std::uint64_t total_bytes{0};
    std::map<std::string, std::uint64_t> languages;
    std::vector<std::string> build_systems;
    std::vector<std::string> signals;
};

class Scanner {
public:
    Manifest scan(const std::filesystem::path& root) const;
    static std::string language_for(const std::filesystem::path& path);
};
}
