import mujoco, mujoco.viewer
model=mujoco.MjModel.from_xml_path("models/foundations/pendulum.xml")
data=mujoco.MjData(model)
mujoco.viewer.launch(model,data)
