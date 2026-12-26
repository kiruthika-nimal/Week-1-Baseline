"""Environment verification script for Week 1 Baseline (Day 2 Setup).

Checks Python, pip, Jupyter (and core notebook packages), and Git.
Exits with status 0 when all required checks pass, or 1 otherwise.
"""

from __future__ import annotations

import importlib.metadata
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def run_command(args: list[str]) -> tuple[bool, str]:
    """Run a command and return (success, combined output)."""
    try:
        completed = subprocess.run(
            args,
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
    except (FileNotFoundError, OSError, subprocess.SubprocessError) as exc:
        return False, str(exc)

    output = (completed.stdout or completed.stderr).strip()
    return completed.returncode == 0, output


def get_package_version(package_name: str) -> str | None:
    """Return installed version of a Python package, or None if missing."""
    try:
        return importlib.metadata.version(package_name)
    except importlib.metadata.PackageNotFoundError:
        return None


def main() -> int:
    print("=" * 60)
    print("WEEK 1 BASELINE - ENVIRONMENT VERIFICATION REPORT")
    print("=" * 60)
    print(f"Operating System : {platform.platform()}")
    print(f"Architecture     : {platform.machine()}")
    print(f"Python Executable: {sys.executable}")
    print(f"Working Directory: {Path.cwd()}")
    print("-" * 60)

    results: dict[str, bool] = {}

    # 1. Python check (require 3.8+)
    py_version = sys.version.replace("\n", " ")
    py_ok = sys.version_info >= (3, 8)
    results["Python"] = py_ok
    print(f"[{'PASS' if py_ok else 'FAIL'}] Python: {py_version}")

    # 2. pip check
    pip_ok, pip_out = run_command([sys.executable, "-m", "pip", "--version"])
    results["pip"] = pip_ok
    print(f"[{'PASS' if pip_ok else 'FAIL'}] pip: {pip_out if pip_out else 'Not found'}")

    # 3. Jupyter check
    jupyter_cmd = shutil.which("jupyter")
    if jupyter_cmd:
        jup_ok, jup_out = run_command([jupyter_cmd, "--version"])
        jup_source = jupyter_cmd
    else:
        jup_ok, jup_out = run_command([sys.executable, "-m", "jupyter", "--version"])
        jup_source = f"{sys.executable} -m jupyter"

    results["Jupyter"] = jup_ok
    print(f"[{'PASS' if jup_ok else 'FAIL'}] Jupyter ({jup_source}):")
    if jup_out:
        for line in jup_out.splitlines():
            print(f"       {line}")
    else:
        print("       Not found")

    # Core Jupyter packages
    print("       Installed Jupyter-related packages:")
    for pkg in ("notebook", "jupyterlab", "ipykernel", "nbconvert", "nbformat"):
        ver = get_package_version(pkg)
        print(f"         - {pkg}: {ver if ver else 'NOT INSTALLED'}")

    # 4. Git check
    git_cmd = shutil.which("git")
    if git_cmd:
        git_ok, git_out = run_command([git_cmd, "--version"])
    else:
        git_ok, git_out = False, "git executable not found on PATH"
    results["Git"] = git_ok
    print(f"[{'PASS' if git_ok else 'FAIL'}] Git: {git_out}")

    # Optional repository context check (informational)
    if git_ok:
        branch_ok, branch_out = run_command([git_cmd, "branch", "--show-current"])
        if branch_ok and branch_out:
            print(f"       Current Git branch: {branch_out}")
        remote_ok, remote_out = run_command([git_cmd, "remote", "get-url", "origin"])
        if remote_ok and remote_out:
            print(f"       Origin remote     : {remote_out}")

    print("-" * 60)
    passed = sum(1 for ok in results.values() if ok)
    total = len(results)
    all_ok = all(results.values())
    print(f"SUMMARY: {passed}/{total} checks passed - {'READY' if all_ok else 'INCOMPLETE'}")
    print("=" * 60)

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
