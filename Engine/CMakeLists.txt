# target
collect_sources(ENGINE_SOURCES "Source")
add_library(Lumen STATIC ${ENGINE_SOURCES})
target_include_directories(Lumen PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/Source")
setup_pch(Lumen "Source/pch.h" "Source/pch.cpp")
