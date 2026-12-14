"""Every MJCF model in the repo must load and step without errors."""

from pathlib import Path

import mujoco
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
MODEL_FILES = sorted(ROOT.glob("models/**/*.xml"))


@pytest.mark.parametrize("model_path", MODEL_FILES,
                         ids=[p.relative_to(ROOT).as_posix()
                              for p in MODEL_FILES])
def test_model_loads_and_steps(model_path):
    model = mujoco.MjModel.from_xml_path(str(model_path))
    data = mujoco.MjData(model)

    for _ in range(10):
        mujoco.mj_step(model, data)

    assert model.nbody >= 1
    assert np.isfinite(data.qpos).all()
    assert np.isfinite(data.qvel).all()
