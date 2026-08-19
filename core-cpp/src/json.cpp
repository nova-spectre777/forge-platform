#include "forge/json.hpp"
#include <sstream>
namespace forge {
std::string json_escape(const std::string& input) {
    std::ostringstream out;
    for (unsigned char c : input) {
        switch (c) {
            case '\\': out << "\\\\"; break;
            case '"': out << "\\\""; break;
            case '\n': out << "\\n"; break;
            case '\r': out << "\\r"; break;
            case '\t': out << "\\t"; break;
            default:
                if (c < 0x20) out << "?"; else out << static_cast<char>(c);
        }
    }
    return out.str();
}

std::string to_json(const Manifest& m) {
    std::ostringstream out;
    out << "{\"root\":\"" << json_escape(m.root) << "\",\"files\":" << m.files
        << ",\"directories\":" << m.directories << ",\"total_bytes\":" << m.total_bytes << ",\"languages\":{";
    bool first=true;
    for (const auto& [k,v] : m.languages) { if(!first) out << ','; first=false; out << '"' << json_escape(k) << "\":" << v; }
    out << "},\"build_systems\":[";
    first=true; for (const auto& v : m.build_systems) { if(!first) out << ','; first=false; out << '"' << json_escape(v) << '"'; }
    out << "],\"signals\":[";
    first=true; for (const auto& v : m.signals) { if(!first) out << ','; first=false; out << '"' << json_escape(v) << '"'; }
    out << "]}";
    return out.str();
}
