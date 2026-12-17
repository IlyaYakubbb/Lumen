# target
collect_sources(ENGINE_SOURCES "Source")
add_library(Lumen STATIC ${ENGINE_SOURCES})
target_include_directories(Lumen PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/Source")
setup_pch(Lumen "Source/pch.h" "Source/pch.cpp")

# compiler options
target_compile_options(Lumen PUBLIC "$<$<CXX_COMPILER_ID:MSVC>:/Zc:preprocessor>")

# deps
find_package(spdlog CONFIG REQUIRED)
target_link_libraries(Lumen PRIVATE spdlog::spdlog)
