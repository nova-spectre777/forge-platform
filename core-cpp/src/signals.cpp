#include "forge/signals.hpp"
#include <algorithm>
#include <fstream>
#include <sstream>

namespace fs = std::filesystem;
namespace forge {
namespace {
bool exists_any(const fs::path& root, std::initializer_list<const char*> names) {
    for (auto* name : names) if (fs::exists(root / name)) return true;
    return false;
}
bool file_contains(const fs::path& p, const std::string& needle) {
    std::ifstream in(p);
    if (!in) return false;
    std::ostringstream ss; ss << in.rdbuf();
    return ss.str().find(needle) != std::string::npos;
}
}

std::vector<std::string> detect_build_systems(const fs::path& root) {
    std::vector<std::string> out;
    if (fs::exists(root/"pyproject.toml")) out.push_back("pyproject");
    if (exists_any(root,{"requirements.txt","setup.py","setup.cfg"})) out.push_back("python-legacy");
    if (fs::exists(root/"package.json")) out.push_back("npm");
    if (fs::exists(root/"go.mod")) out.push_back("go-modules");
    if (fs::exists(root/"Cargo.toml")) out.push_back("cargo");
    if (exists_any(root,{"pom.xml","build.gradle","build.gradle.kts"})) out.push_back("jvm");
    if (fs::exists(root/"CMakeLists.txt")) out.push_back("cmake");
    if (fs::exists(root/"Makefile")) out.push_back("make");
    if (fs::exists(root/"Dockerfile")) out.push_back("docker");
    return out;
}

std::vector<std::string> detect_signals(const fs::path& root) {
    std::vector<std::string> out;
    if (fs::exists(root/"requirements.txt")) {
        if (file_contains(root/"requirements.txt", "Flask") || file_contains(root/"requirements.txt", "flask")) out.push_back("framework:flask");
        if (file_contains(root/"requirements.txt", "Django") || file_contains(root/"requirements.txt", "django")) out.push_back("framework:django");
    }
    if (fs::exists(root/"package.json")) {
        if (file_contains(root/"package.json", "react")) out.push_back("framework:react");
        if (file_contains(root/"package.json", "express")) out.push_back("framework:express");
        if (!fs::exists(root/"tsconfig.json")) out.push_back("migration:typescript-candidate");
    }
    if (!fs::exists(root/".github/workflows")) out.push_back("ci:missing-github-actions");
    if (!fs::exists(root/"Dockerfile")) out.push_back("container:missing-dockerfile");
    if (!fs::exists(root/"tests") && !fs::exists(root/"test")) out.push_back("tests:missing-conventional-dir");
    return out;
}
}
