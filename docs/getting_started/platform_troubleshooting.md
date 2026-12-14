# Platform Troubleshooting

Problems specific to OS, GPU, and display setup.

## Viewer won't open (Windows)

- Update GPU drivers — MuJoCo's viewer uses OpenGL/Vulkan.
- If you have an integrated GPU only, the viewer still works but may
  be slow; the smoke test (`verify_mujoco_smoke_test.py`) runs
  headless and is enough for most course work.
- Remote desktop / VM: 3D acceleration is often unavailable. Use
  headless scripts; the viewer is only needed for visual inspection.

## Viewer won't open (Linux)

- Missing GL libraries: `sudo apt install libgl1 libegl1`.
- Wayland quirks: try `MUJOCO_GL=glfw` or `MUJOCO_GL=egl` environment
  variables before launching.
- SSH sessions have no display — run headless or use X11 forwarding.

## WSL2

- WSL2 supports GPU passthrough for OpenGL/Vulkan on Windows 11 with
  recent drivers; if the viewer crashes, fall back to headless mode —
  every course activity has a non-viewer path.
- File paths: use `/mnt/c/...` paths or keep the repo inside the WSL
  filesystem (`~/repos`) for better I/O performance.

## Performance

- MuJoCo is CPU-bound for small models; the BalanceBot should run
  thousands of steps per second.
- If stepping feels slow, check you're not calling `mj_forward`
  manually every step — `mj_step` already does it.
- `python -X importtime -c "import mujoco"` helps diagnose slow
  imports, not slow stepping.

## Still stuck?

Run `python scripts/academy_doctor.py` and share its output, plus:

- OS version, Python version (`python --version`),
  `pip show mujoco`,
- the exact command and full error text.
