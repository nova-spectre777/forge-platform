cmake_minimum_required(VERSION 3.20)
project(forge_core LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_library(forgecore
    src/scanner.cpp
    src/json.cpp
    src/signals.cpp
)
target_include_directories(forgecore PUBLIC include)
add_executable(forge-scan src/main.cpp)
target_link_libraries(forge-scan PRIVATE forgecore)
enable_testing()
add_executable(forge-core-tests tests/test_scanner.cpp)
target_link_libraries(forge-core-tests PRIVATE forgecore)
add_test(NAME forge-core-tests COMMAND forge-core-tests)
