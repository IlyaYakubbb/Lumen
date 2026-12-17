import argparse
import os
import shutil
import subprocess
import sys
from enum import StrEnum
from pathlib import Path


# Enums
class BuildType(StrEnum):
    Debug = "Debug"
    Release = "Release"


class Action(StrEnum):
    CLEAN = "clean"
    GENERATE = "generate"
    BUILD = "build"
    FORMAT = "clang_format"


# Paths
class Paths:
    ROOT_FOLDER = Path(__file__).resolve().parents[1]
    AUTOMATION_FOLDER = ROOT_FOLDER / "Automation"
    CONAN_FOLDER = AUTOMATION_FOLDER / "Conan"
    SCRIPTS_FOLDER = AUTOMATION_FOLDER / "Scripts"
    ENGINE_FOLDER = ROOT_FOLDER / "Engine"
    SANDBOX_FOLDER = ROOT_FOLDER / "SandBox"
    BUILD_FOLDER = ROOT_FOLDER / "_build"
    CONAN_TOOLCHAIN_FOLDER = BUILD_FOLDER / "conan_toolchain.cmake"


# Manual configuration
class Config:
    PLATFORMS = {
        "win32": {
            "cmake_args": ["-G", "Visual Studio 18 2026", "-A", "x64"],
            "conan_profile_prefix": "win",
        },
    }
    SOURCE_FOLDERS = (
        Paths.ENGINE_FOLDER / "Source",
        Paths.SANDBOX_FOLDER / "Source",
    )


# Build
def run_command(command):
    subprocess.run(command, cwd=Paths.ROOT_FOLDER, check=True)


def clean():
    if Paths.BUILD_FOLDER.exists():
        shutil.rmtree(Paths.BUILD_FOLDER)
        print(f"Removed {Paths.BUILD_FOLDER}.")


def install_dependencies(profile_name):
    profile_path = Paths.CONAN_FOLDER / "Profiles" / profile_name
    run_command(["conan", "install", Paths.CONAN_FOLDER, "-of", Paths.BUILD_FOLDER,
                 "-pr:a", profile_path, "--build=missing"])


def generate_project_files(configuration):
    platform = Config.PLATFORMS.get(sys.platform)
    if platform is None:
        sys.exit(f"Unsupported build platform: {sys.platform}")

    install_dependencies(platform["conan_profile_prefix"] + configuration.value)

    command = [
        "cmake", "-S", Paths.ROOT_FOLDER, "-B", Paths.BUILD_FOLDER,
        *platform["cmake_args"], "--toolchain", Paths.CONAN_TOOLCHAIN_FOLDER,
    ]
    run_command(command)


def build_project(configuration):
    generate_project_files(configuration)
    run_command(["cmake", "--build", Paths.BUILD_FOLDER, "--config", configuration.value, "--parallel"])


# Formatting
def get_source_files(source_dir, extensions):
    source_files = []
    for root, _, files in os.walk(source_dir):
        for file in files:
            if any(file.endswith(ext) for ext in extensions):
                source_files.append(os.path.join(root, file))
    return source_files


def run_clang_format(source_dir):
    extensions = [".cpp", ".h", ".hpp"]
    format_sources = get_source_files(source_dir, extensions)

    if not format_sources:
        print(f"No matching source files found in {source_dir}.")
        return

    command = ["clang-format", "--style=file:Automation/.clang-format", "-i"] + format_sources
    run_command(command)


def format_project():
    for source_dir in Config.SOURCE_FOLDERS:
        run_clang_format(source_dir)


# Command line
def main():
    parser = argparse.ArgumentParser(description="Lumen automation")
    parser.add_argument("action", type=Action, choices=list(Action), help="Action to perform")
    parser.add_argument("--config", "--configuration", type=BuildType, choices=list(BuildType),
                        default=BuildType.Debug, help="Build configuration")
    args = parser.parse_args()

    actions = {
        Action.CLEAN: clean,
        Action.GENERATE: lambda: generate_project_files(args.config),
        Action.BUILD: lambda: build_project(args.config),
        Action.FORMAT: format_project,
    }
    actions[args.action]()


if __name__ == "__main__":
    main()
