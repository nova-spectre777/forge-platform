#include "forge/scanner.hpp"
#include "forge/json.hpp"
#include <cassert>
#include <filesystem>
#include <fstream>
#include <iostream>
namespace fs=std::filesystem;
int main() {
    auto root = fs::temp_directory_path()/"forge-core-test";
    fs::remove_all(root); fs::create_directories(root/"src");
    std::ofstream(root/"src"/"app.py") << "print('x')\n";
    std::ofstream(root/"package.json") << "{\"dependencies\":{\"react\":\"x\"}}";
    forge::Scanner s; auto m=s.scan(root);
    assert(m.files==2);
    assert(m.languages["Python"]==1);
    assert(!m.build_systems.empty());
    assert(forge::Scanner::language_for("x.ts")=="TypeScript");
    auto json=forge::to_json(m);
    assert(json.find("\"files\":2")!=std::string::npos);
    fs::remove_all(root);
    std::cout << "forge-core-tests ok\n";
}
