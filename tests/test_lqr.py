"""Tests for the discrete LQR gain computation in src.controllers.lqr."""

import numpy as np

from src.controllers.lqr import dlqr


def test_dlqr_stabilizes_double_integrator():
    """u = -Kx should drive a discrete double integrator to zero."""
    dt = 0.02
    A = np.array([[1.0, dt],
                  [0.0, 1.0]])
    B = np.array([[0.0],
                  [dt]])
    Q = np.diag([10.0, 1.0])
    R = np.array([[1.0]])

    K = dlqr(A, B, Q, R)
    assert K.shape == (1, 2)

    # Closed loop must be stable.
    A_cl = A - B @ K
    assert max(abs(np.linalg.eigvals(A_cl))) < 1.0

    # Simulate: state should decay toward zero.
    x = np.array([[1.0], [0.0]])
    for _ in range(500):
        x = A_cl @ x
    assert np.linalg.norm(x) < 1e-3


def test_dlqr_gain_satisfies_costate_are():
    """K must come from a P solving the discrete algebraic Riccati eq."""
    from scipy.linalg import solve_discrete_are

    A = np.array([[1.0, 1.0],
                  [0.0, 1.0]])
    B = np.array([[0.0],
                  [1.0]])
    Q = np.eye(2)
    R = np.array([[1.0]])

    K = dlqr(A, B, Q, R)
    P = solve_discrete_are(A, B, Q, R)
    K_expected = np.linalg.solve(R + B.T @ P @ B, B.T @ P @ A)

    np.testing.assert_allclose(K, K_expected, atol=1e-10)
