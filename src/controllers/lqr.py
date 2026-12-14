"""Discrete-time LQR gain computation.

Used as a reference controller for the cart-pole and BalanceBot stages.
For a discrete system::

    x[k+1] = A x[k] + B u[k]

the optimal state feedback u = -K x minimizes the quadratic cost

    sum_k (x[k]' Q x[k] + u[k]' R u[k]).
"""

import numpy as np
from scipy.linalg import solve_discrete_are


def dlqr(A, B, Q, R):
    """Compute the discrete LQR gain K for the pair (A, B).

    Parameters
    ----------
    A, B : array_like
        State and input matrices of the discrete-time system.
    Q : array_like
        State cost matrix (positive semi-definite).
    R : array_like
        Input cost matrix (positive definite).

    Returns
    -------
    K : ndarray
        State feedback gain such that u = -K x is optimal.
    """
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    Q = np.asarray(Q, dtype=float)
    R = np.asarray(R, dtype=float)

    P = solve_discrete_are(A, B, Q, R)
    K = np.linalg.solve(R + B.T @ P @ B, B.T @ P @ A)
    return K
