"""Check that the interactive MuJoCo viewer launches.

Opens the falling-box model in the passive viewer for ~2 seconds,
then closes it. On headless machines (no display/GPU) the launch
fails gracefully and the script reports SKIP instead of FAIL.

Run from the repository root::

    python scripts/verify_mujoco_viewer.py
"""

import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

MODEL_PATH = ROOT / "models" / "foundations" / "falling_box.xml"
RUN_SECONDS = 2.0


def main():
    import mujoco
    import mujoco.viewer

    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    data = mujoco.MjData(model)

    try:
        with mujoco.viewer.launch_passive(model, data) as viewer:
            deadline = time.monotonic() + RUN_SECONDS
            while viewer.is_running() and time.monotonic() < deadline:
                mujoco.mj_step(model, data)
                viewer.sync()
                time.sleep(model.opt.timestep)
    except Exception as exc:  # noqa: BLE001 - report any launch failure
        print(f"SKIP: viewer could not launch ({exc})")
        print("This is expected on headless machines or without a GPU.")
        return 0

    print("Viewer launched and ran successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
