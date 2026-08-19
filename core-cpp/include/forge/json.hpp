#pragma once
#include <string>
#include "forge/scanner.hpp"
namespace forge {
std::string json_escape(const std::string& input);
std::string to_json(const Manifest& manifest);
}
