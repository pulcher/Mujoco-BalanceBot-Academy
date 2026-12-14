"""Academy doctor: one-command health check for the whole repo.

Runs the environment check, loads every MJCF model under models/,
steps each one briefly, and confirms the course scripts and tests
exist. Prints a summary and exits non-zero if anything fails.

Run from the repository root::

    python scripts/academy_doctor.py
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

EXPECTED_SCRIPTS = [
    "verify_environment.py",
    "verify_mujoco_smoke_test.py",
    "verify_mujoco_viewer.py",
    "academy_doctor.py",
]
EXPECTED_TESTS = [
    "test_pid.py",
    "test_mujoco_models.py",
    "test_lqr.py",
    "test_balance_bot_env.py",
]


def check_models():
    """Load and step every XML model; return list of failures."""
    import mujoco

    failures = []
    models = sorted(ROOT.glob("models/**/*.xml"))
    if not models:
        return ["no XML models found under models/"]

    for path in models:
        rel = path.relative_to(ROOT)
        try:
            model = mujoco.MjModel.from_xml_path(str(path))
            data = mujoco.MjData(model)
            for _ in range(10):
                mujoco.mj_step(model, data)
            print(f"  [OK]   {rel} "
                  f"(bodies={model.nbody}, joints={model.njnt}, "
                  f"actuators={model.nu})")
        except Exception as exc:  # noqa: BLE001 - collect all failures
            failures.append(f"{rel}: {exc}")
            print(f"  [FAIL] {rel}: {exc}")
    return failures


def main():
    print("Academy doctor")
    print("=" * 60)

    failures = []

    print("\nEnvironment:")
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "verify_environment.py")],
        capture_output=True, text=True)
    print(result.stdout, end="")
    if result.returncode != 0:
        failures.append("environment check failed")

    print("\nModels:")
    try:
        failures.extend(check_models())
    except ImportError:
        failures.append("mujoco is not installed")
        print("  [FAIL] mujoco import failed")

    print("\nCourse files:")
    for name in EXPECTED_SCRIPTS:
        ok = (ROOT / "scripts" / name).exists()
        print(f"  [{'OK' if ok else 'FAIL'}]   scripts/{name}")
        if not ok:
            failures.append(f"missing scripts/{name}")
    for name in EXPECTED_TESTS:
        ok = (ROOT / "tests" / name).exists()
        print(f"  [{'OK' if ok else 'FAIL'}]   tests/{name}")
        if not ok:
            failures.append(f"missing tests/{name}")

    print("\n" + "=" * 60)
    if failures:
        print(f"DOCTOR: {len(failures)} problem(s) found")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("DOCTOR: all checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
