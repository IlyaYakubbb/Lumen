# target
collect_sources(SANDBOX_SOURCES "Source")
add_executable(SandBox ${SANDBOX_SOURCES})
target_include_directories(SandBox PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/Source")
target_link_libraries(SandBox PRIVATE Lumen)
