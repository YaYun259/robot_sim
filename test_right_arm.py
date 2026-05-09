"""
Test: G1 right arm joint position control in MuJoCo
Moves each right arm joint through a sine wave to verify control works.
"""
import time
import numpy as np
import mujoco
import mujoco.viewer

# ── 配置 ──
SIM_DT = 0.01
DURATION = 10.0

# 右臂 actuator 索引
RIGHT_ARM_ACTUATORS = {
    "right_shoulder_pitch": 22,
    "right_shoulder_roll":  23,
    "right_shoulder_yaw":   24,
    "right_elbow":          25,
    "right_wrist_roll":     26,
    "right_wrist_pitch":    27,
    "right_wrist_yaw":      28,
}

# ── 加载模型 ──
xml_path = "/home/ggggu/robot_sim/unitree_mujoco/unitree_robots/g1/scene.xml"
model = mujoco.MjModel.from_xml_path(xml_path)
data = mujoco.MjData(model)
model.opt.timestep = SIM_DT

# ── 启动 viewer ──
viewer = mujoco.viewer.launch_passive(model, data)
viewer.cam.distance = 2.5
viewer.cam.azimuth = 90
viewer.cam.elevation = -20
viewer.cam.lookat[:] = (0.3, -0.3, 0.5)

sim_time = 0.0
print("Moving right arm joints... (close viewer window to stop)")
while viewer.is_running():
    data.ctrl[RIGHT_ARM_ACTUATORS["right_shoulder_pitch"]] = 0.6 * np.sin(0.8 * sim_time)
    data.ctrl[RIGHT_ARM_ACTUATORS["right_shoulder_roll"]]  = 0.3 * np.sin(0.6 * sim_time)
    data.ctrl[RIGHT_ARM_ACTUATORS["right_shoulder_yaw"]]   = 0.2 * np.sin(0.5 * sim_time)
    data.ctrl[RIGHT_ARM_ACTUATORS["right_elbow"]] = 0.5 * np.sin(0.7 * sim_time + 1.0)
    data.ctrl[RIGHT_ARM_ACTUATORS["right_wrist_roll"]]  = 0.2 * np.sin(1.2 * sim_time)
    data.ctrl[RIGHT_ARM_ACTUATORS["right_wrist_pitch"]] = 0.3 * np.sin(1.0 * sim_time + 0.5)
    data.ctrl[RIGHT_ARM_ACTUATORS["right_wrist_yaw"]]   = 0.2 * np.sin(0.9 * sim_time + 2.0)

    mujoco.mj_step(model, data)
    sim_time += SIM_DT

    viewer.sync()
    time.sleep(SIM_DT)

print("Done!")
