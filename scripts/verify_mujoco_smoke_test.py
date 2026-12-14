"""Headless smoke test: load a MuJoCo model and step the simulation.

Loads `models/foundations/falling_box.xml`, steps it 100 times, and
prints the final body height so you can confirm gravity is working.
No viewer is opened, so this runs on machines without a display.

Run from the repository root::

    python scripts/verify_mujoco_smoke_test.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

MODEL_PATH = ROOT / "models" / "foundations" / "falling_box.xml"
STEPS = 100


def main():
    import mujoco

    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    data = mujoco.MjData(model)

    for _ in range(STEPS):
        mujoco.mj_step(model, data)

    # Body 1 is the falling box; body 0 is the world.
    height = data.xpos[1][2]
    print(f"Loaded {MODEL_PATH.name}: {model.nbody} bodies, "
          f"{model.njnt} joints")
    print(f"Stepped {STEPS} times; box height z = {height:.3f} m")

    if height >= 1.0:
        print("FAIL: box did not fall - check the model and gravity.")
        return 1
    print("Smoke test OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
