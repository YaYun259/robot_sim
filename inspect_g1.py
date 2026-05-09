import mujoco
from pathlib import Path

scene_path = Path.home() / "robot_sim" / "unitree_mujoco" / "unitree_robots" / "g1" / "scene.xml"
print(f"Loading: {scene_path}")

model = mujoco.MjModel.from_xml_path(str(scene_path))

print("\n========== 所有 Joints ==========")
for i in range(model.njnt):
    name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, i)
    print(f"  [{i:2d}] {name}")

print("\n========== 所有 Actuators ==========")
for i in range(model.nu):
    name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i)
    print(f"  [{i:2d}] {name}")

print("\n========== 所有 Bodies (含右臂/手腕/手) ==========")
for i in range(model.nbody):
    name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_BODY, i)
    if name:
        print(f"  [{i:2d}] {name}")

print("\n========== 所有 Sites ==========")
for i in range(model.nsite):
    name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_SITE, i)
    if name:
        print(f"  [{i:2d}] {name}")
