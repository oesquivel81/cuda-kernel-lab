"""Commands for NVIDIA Nsight Systems profiling and analysis."""

from pathlib import Path
import os
import shutil
import subprocess
import sys


_DEFAULT_NSIGHT_PATHS = (
    Path(
        r"C:\Program Files\NVIDIA Corporation"
        r"\Nsight Systems 2024.4.2"
        r"\target-windows-x64\nsys.exe"
    ),
    Path(
        r"C:\Program Files\NVIDIA Corporation"
        r"\Nsight Systems 2023.4.4"
        r"\target-windows-x64\nsys.exe"
    ),
)


def find_nsys():
    """Return the Nsight Systems executable path."""

    found = shutil.which("nsys")

    if found:
        return Path(found)

    for candidate in _DEFAULT_NSIGHT_PATHS:
        if candidate.exists():
            return candidate

    raise FileNotFoundError(
        "No se encontró nsys.exe. Instala NVIDIA Nsight Systems "
        "o añade su carpeta al PATH."
    )


def _environment():
    """Create an environment for Nsight commands."""

    environment = os.environ.copy()
    python_executable = Path(sys.executable)
    scripts_directory = python_executable.parent

    environment["NSYSPYTHONEXE"] = str(python_executable)

    environment["PATH"] = (
        str(scripts_directory)
        + os.pathsep
        + environment.get("PATH", "")
    )

    return environment


def profile(executable, output, trace="cuda,nvtx,osrt"):
    """Capture a CUDA executable with Nsight Systems."""

    executable = Path(executable)
    output = Path(output)

    if not executable.exists():
        raise FileNotFoundError(
            f"No se encontró el ejecutable: {executable}"
        )

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    command = [
        str(find_nsys()),
        "profile",
        f"--trace={trace}",
        "--sample=none",
        "--force-overwrite=true",
        f"--output={output}",
        str(executable),
    ]

    return subprocess.run(
        command,
        env=_environment(),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def stats(
    report,
    reports="cuda_api_sum,cuda_gpu_kern_sum",
):
    """Generate text statistics from an Nsight report."""

    report = Path(report)

    if not report.exists():
        raise FileNotFoundError(
            f"No se encontró el reporte: {report}"
        )

    command = [
        str(find_nsys()),
        "stats",
        "--report",
        reports,
        str(report),
    ]

    return subprocess.run(
        command,
        env=_environment(),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def recipe(report, recipe_name, output):
    """Execute an Nsight Systems recipe."""

    report = Path(report)
    output = Path(output)

    if not report.exists():
        raise FileNotFoundError(
            f"No se encontró el reporte: {report}"
        )

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    command = [
        str(find_nsys()),
        "recipe",
        recipe_name,
        "--input",
        str(report),
        "--output",
        str(output),
        "--force-overwrite",
    ]

    return subprocess.run(
        command,
        env=_environment(),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def print_result(result):
    """Print the result of an Nsight command."""

    if result.stdout:
        print(result.stdout)

    if result.stderr:
        print(result.stderr)

    print("Exit code:", result.returncode)