"""Tests for the BalanceBot simulation environment wrapper."""

from pathlib import Path

import mujoco
import numpy as np
import pytest

from src.simulations.balance_bot_env import DEFAULT_MODEL, BalanceBotEnv

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "balance_bot" / "balance_bot.xml"


def _model_is_complete():
    """True once Stage 2 has filled in the BalanceBot model."""
    model = mujoco.MjModel.from_xml_path(str(MODEL_PATH))
    return model.nu >= 2 and model.njnt >= 3


requires_complete_model = pytest.mark.skipif(
    not _model_is_complete(),
    reason="BalanceBot model is still a Stage 2 placeholder",
)


def test_default_model_path_exists():
    assert DEFAULT_MODEL.exists()
    assert MODEL_PATH.exists()


@requires_complete_model
def test_env_reset_returns_observation():
    env = BalanceBotEnv(MODEL_PATH)
    obs = env.reset()
    assert obs.shape == (3,)
    assert np.isfinite(obs).all()


@requires_complete_model
def test_env_step_accepts_two_wheel_action():
    env = BalanceBotEnv(MODEL_PATH)
    env.reset()
    obs, done, info = env.step([0.5, -0.5])
    assert obs.shape == (3,)
    assert isinstance(done, (bool, np.bool_))


@requires_complete_model
def test_env_rejects_wrong_action_size():
    env = BalanceBotEnv(MODEL_PATH)
    env.reset()
    with pytest.raises(ValueError):
        env.step([1.0])


@requires_complete_model
def test_tilt_starts_near_zero_when_upright():
    env = BalanceBotEnv(MODEL_PATH)
    env.reset()
    assert abs(env.tilt) < 1e-6


@requires_complete_model
def test_initial_tilt_causes_episode_to_end_at_fall_threshold():
    env = BalanceBotEnv(MODEL_PATH)
    obs = env.reset(tilt=0.1)
    assert obs[0] == pytest.approx(0.1)

    for _ in range(1000):
        obs, done, _ = env.step([0.0, 0.0])
        if done:
            break

    assert done
    assert abs(obs[0]) > np.deg2rad(30)
