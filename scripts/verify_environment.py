"""Verify the Python environment has everything the academy needs.

Checks the Python version and imports every package in
requirements.txt, printing a PASS/FAIL line per check. Exits with
status 1 if anything is missing so it can be used in CI or the
academy_doctor script.

Run from the repository root::

    python scripts/verify_environment.py
"""

import importlib
import sys

MIN_PYTHON = (3, 11)

REQUIRED_PACKAGES = {
    "mujoco": "MuJoCo physics engine and Python bindings",
    "mujoco.viewer": "interactive MuJoCo viewer",
    "numpy": "array math used by controllers and logging",
    "matplotlib": "plotting simulation results",
    "scipy": "scientific routines (LQR, signal processing)",
    "control": "control-systems library for analysis",
}


def check_python_version():
    ok = sys.version_info >= MIN_PYTHON
    print(f"[{'PASS' if ok else 'FAIL'}] Python {sys.version.split()[0]} "
          f"(need >= {MIN_PYTHON[0]}.{MIN_PYTHON[1]})")
    return ok


def check_package(module_name, description):
    try:
        module = importlib.import_module(module_name)
        version = getattr(module, "__version__", "unknown")
        print(f"[PASS] {module_name:<18} {version:<12} {description}")
        return True
    except ImportError as exc:
        print(f"[FAIL] {module_name:<18} missing: {exc}")
        return False


def main():
    print("Academy environment check")
    print("=" * 60)

    results = [check_python_version()]
    for name, desc in REQUIRED_PACKAGES.items():
        results.append(check_package(name, desc))

    print("=" * 60)
    if all(results):
        print("Environment OK - all checks passed.")
        return 0
    print("Environment INCOMPLETE - see failures above.")
    print("Fix with: pip install -r requirements.txt")
    return 1


if __name__ == "__main__":
    sys.exit(main())
