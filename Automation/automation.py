"""Build and format Lumen from any working directory."""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WINDOWS = sys.platform == "win32"
PLATFORM = "windows" if WINDOWS else "linux"
BUILD = ROOT / "_build"
CONAN = ROOT / "Automation" / "Conan"
SOURCES = ("Engine/Source", "SandBox/Source")
EXTENSIONS = {".cpp", ".h", ".hpp"}


def run(*args):
    subprocess.run(args, cwd=ROOT, check=True)


def clean():
    if BUILD.is_symlink() or BUILD.resolve() != BUILD:
        raise RuntimeError(f"Refusing to clean a redirected build directory: {BUILD}")
    if BUILD.exists():
        shutil.rmtree(BUILD)


def build(config):
    folder = BUILD if WINDOWS else BUILD / "linux" / config
    profile = CONAN / "Profiles" / PLATFORM
    settings = ["-s:h", f"build_type={config}", "-s:b", "build_type=Release"]
    if WINDOWS:
        generator = ["-G", "Visual Studio 18 2026", "-A", "x64"]
        settings += ["-s:h", f"compiler.runtime_type={config}"]
    else:
        version = subprocess.check_output(["g++", "-dumpversion"], text=True).strip().split(".")[0]
        settings += ["-s:a", f"compiler.version={version}"]
        generator = ["-G", "Ninja", f"-DCMAKE_BUILD_TYPE={config}"]

    run("conan", "install", CONAN, "-of", folder, "-pr:h", profile, "-pr:b", profile,
        *settings, "--build=missing")
    run("cmake", "-S", ".", "-B", folder, *generator, "--toolchain", folder / "conan_toolchain.cmake")
    run("cmake", "--build", folder, "--config", config, "--parallel")


def staged_files():
    names = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only", "-z", "--diff-filter=ACMR", "--", *SOURCES], cwd=ROOT
    )
    return [Path(os.fsdecode(name)) for name in names.split(b"\0") if name]


def format_sources(check, staged):
    paths = staged_files() if staged else (p.relative_to(ROOT) for src in SOURCES for p in (ROOT / src).rglob("*"))
    files = sorted(p for p in paths if p.suffix in EXTENSIONS and (ROOT / p).is_file() and not (ROOT / p).is_symlink())
    for start in range(0, len(files), 64):
        batch = files[start:start + 64]
        diff = ["git", "diff", "--quiet", "--", *batch]
        if staged and subprocess.run(diff, cwd=ROOT).returncode:
            raise RuntimeError("Partially staged C++ files detected. Format and stage the intended changes first.")
        flags = ["--dry-run", "--Werror"] if check else ["-i"]
        run("clang-format", "--style=file:Automation/.clang-format", *flags, *batch)
        if staged and subprocess.run(diff, cwd=ROOT).returncode:
            raise RuntimeError("Formatting changed files. Review and stage them before retrying.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["clean", "build", "format_src"])
    parser.add_argument("--config", choices=["Debug", "Release", "All"], default="Debug")
    parser.add_argument("--clean", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--staged", action="store_true")
    args = parser.parse_args()

    if args.action == "format_src":
        format_sources(args.check, args.staged)
        return
    if not WINDOWS and sys.platform != "linux":
        sys.exit(f"Unsupported build platform: {sys.platform}")
    if args.action == "clean" or args.clean:
        clean()
    if args.action == "build":
        for config in (["Debug", "Release"] if args.config == "All" else [args.config]):
            build(config)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
    except (OSError, RuntimeError) as error:
        sys.exit(str(error))
