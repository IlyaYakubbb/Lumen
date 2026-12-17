# general
cmake_minimum_required(VERSION 3.25)
set(CMAKE_SUPPRESS_REGENERATION ON)

# project
project(Lumen VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

set(CMAKE_RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin")
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/lib")

# compiler options
if(MSVC)
    add_compile_options(/W4 /external:anglebrackets /external:W0)
endif()

# targets
include(Automation/CMake/CMakeHelpers.cmake)
add_subdirectory(Engine)
add_subdirectory(SandBox)

set_property(GLOBAL PROPERTY USE_FOLDERS ON)
set_target_properties(Lumen SandBox PROPERTIES FOLDER "Engine")
set_property(DIRECTORY PROPERTY VS_STARTUP_PROJECT SandBox)
