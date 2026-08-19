#include "forge/scanner.hpp"
#include "forge/signals.hpp"
#include <algorithm>
#include <system_error>
#include <unordered_map>

namespace fs = std::filesystem;
namespace forge {

std::string Scanner::language_for(const fs::path& path) {
    static const std::unordered_map<std::string, std::string> map = {
        {".py","Python"},{".js","JavaScript"},{".mjs","JavaScript"},{".cjs","JavaScript"},
        {".ts","TypeScript"},{".tsx","TypeScript"},{".jsx","JavaScript"},
        {".go","Go"},{".rs","Rust"},{".java","Java"},{".kt","Kotlin"},
        {".c","C"},{".h","C/C++ Header"},{".cc","C++"},{".cpp","C++"},{".cxx","C++"},{".hpp","C/C++ Header"},
        {".rb","Ruby"},{".php","PHP"},{".cs","C#"},{".swift","Swift"},{".scala","Scala"},
        {".sh","Shell"},{".sql","SQL"},{".html","HTML"},{".css","CSS"},{".scss","SCSS"},
        {".vue","Vue"},{".svelte","Svelte"},{".lua","Lua"}
    };
    auto ext = path.extension().string();
    std::transform(ext.begin(), ext.end(), ext.begin(), [](unsigned char c){ return std::tolower(c); });
    auto it = map.find(ext);
    return it == map.end() ? std::string{} : it->second;
}

Manifest Scanner::scan(const fs::path& input) const {
    std::error_code ec;
    fs::path root = fs::weakly_canonical(input, ec);
    if (ec || !fs::exists(root) || !fs::is_directory(root)) {
        throw std::runtime_error("repository root is not a readable directory");
    }
    Manifest m;
    m.root = root.string();
    const std::vector<std::string> ignored = {".git", "node_modules", ".venv", "venv", "build", "dist", "target", ".idea", ".vscode"};
    fs::recursive_directory_iterator it(root, fs::directory_options::skip_permission_denied, ec), end;
    for (; it != end; it.increment(ec)) {
        if (ec) { ec.clear(); continue; }
        const auto& p = it->path();
        if (it->is_directory(ec)) {
            ++m.directories;
            auto name = p.filename().string();
            if (std::find(ignored.begin(), ignored.end(), name) != ignored.end()) it.disable_recursion_pending();
            continue;
        }
        if (!it->is_regular_file(ec)) continue;
        ++m.files;
        m.total_bytes += static_cast<std::uint64_t>(it->file_size(ec));
        auto lang = language_for(p);
        if (!lang.empty()) ++m.languages[lang];
    }
    m.build_systems = detect_build_systems(root);
    m.signals = detect_signals(root);
    return m;
}
}
