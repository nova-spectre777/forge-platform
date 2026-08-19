#pragma once
#include <filesystem>
#include <string>
#include <vector>
namespace forge {
std::vector<std::string> detect_build_systems(const std::filesystem::path& root);
std::vector<std::string> detect_signals(const std::filesystem::path& root);
}
