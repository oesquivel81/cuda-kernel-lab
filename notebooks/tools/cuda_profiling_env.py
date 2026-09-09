"""Environment configuration for CUDA and Nsight Systems on Windows."""

from pathlib import Path
import os
import shutil
import sys


CUDA_BIN = Path(r"E:\Cuda\bin")

MSVC_BIN = Path(
    r"C:\Program Files (x86)\Microsoft Visual Studio"
    r"\2022\BuildTools\VC\Tools\MSVC"
    r"\14.44.35207\bin\Hostx64\x64"
)

NSYS_BIN = Path(
    r"C:\Program Files\NVIDIA Corporation"
    r"\Nsight Systems 2024.4.2"
    r"\target-windows-x64"
)


def configure():
    """Add the required development tools to the current PATH."""

    required_paths = [
        Path(sys.executable).parent,
        CUDA_BIN,
        MSVC_BIN,
        NSYS_BIN,
    ]

    current_entries = os.environ.get("PATH", "").split(os.pathsep)

    new_entries = [
        str(path)
        for path in required_paths
        if path.exists()
    ]

    os.environ["PATH"] = os.pathsep.join(
        new_entries + current_entries
    )

    os.environ["NSYSPYTHONEXE"] = sys.executable


def status():
    """Display the current profiling environment."""

    configure()

    print("CUDA / Nsight Systems environment")
    print("=" * 60)
    print("Python:", sys.executable)
    print("nvcc:  ", shutil.which("nvcc"))
    print("cl.exe:", shutil.which("cl.exe"))
    print("nsys:  ", shutil.which("nsys"))