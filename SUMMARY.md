# 机器人写字仿真项目 — 进度总结

> 基于宇树 G1 人形机器人 + MuJoCo 物理引擎，在纯仿真环境中实现机器人写字控制。

---

## 环境搭建

| 项目 | 状态 |
|---|---|
| WSL2 + Ubuntu 22.04 | ✅ 完成 |
| MuJoCo Python (3.8.0) | ✅ 完成 |
| Python 虚拟环境 `mujoco_env` | ✅ 完成 |
| 宇树 unitree_mujoco 项目 | ✅ 可用 |
| Git + GitHub 远程仓库 | ✅ 完成 |

**激活环境：**
```bash
source ~/robot_sim/mujoco_env/bin/activate
```

---

## 模型信息

- **型号：** G1 29dof
- **主文件：** `unitree_robots/g1/scene.xml` → `g1_29dof.xml`
- **全身关节：** 29 个 (6 腿 + 3 腰 + 6 左臂 + 6 右臂 + 2 自由度浮动基座)
- **右手末端 body：** `right_wrist_yaw_link`（body id: 30，无手指关节）
- **无现成 site 可用于笔尖附着**

### 右臂 actuator 索引

| Index | 名称 | 说明 |
|---|---|---|
| 22 | `right_shoulder_pitch` | 肩部俯仰 |
| 23 | `right_shoulder_roll` | 肩部侧摆 |
| 24 | `right_shoulder_yaw` | 肩部偏航 |
| 25 | `right_elbow` | 肘部 |
| 26 | `right_wrist_roll` | 手腕旋转 |
| 27 | `right_wrist_pitch` | 手腕俯仰 |
| 28 | `right_wrist_yaw` | 手腕偏航 |

---

## 已修改配置

- `unitree_mujoco/simulate_python/config.py`
  - `SIMULATE_DT = 0.01`（原 0.005，物理步长 100Hz）
  - `VIEWER_DT = 0.033`（原 0.02，渲染帧率 ~30fps）

---

## 当前脚本

| 脚本 | 说明 |
|---|---|
| `inspect_g1.py` | 导出 G1 模型关节/执行器/Body/Site 信息 |
| `test_right_arm.py` | 右臂关节正弦振荡测试（当前有问题，见下方） |

---

## 已知问题

1. **`test_right_arm.py` 运行时 G1 直接倒下** — 原因在于 G1 有浮动基座（`floating_base_joint`），初始 qpos 未被正确设置，且只有右臂控制信号而没有下半身平衡/支撑控制。机器人无平衡算法，在重力作用下自然倒下。

2. **需要在仿真中固定躯干或启用全身控制**，不能只控制单臂。

---

## 建议后续方向

### 方案 A：固定下半身（推荐用于写字仿真）
- 修改 XML，将骨盆 `pelvis` 固定在 world 中，或通过 `weld` 约束将 G1 固定在地面
- 只控制右臂 7 个关节 + 腰部 3 个关节进行写字轨迹规划

### 方案 B：使用 MuJoCo 的平衡控制
- 为腿部关节添加 PD 控制器，保持站立姿势
- 在右臂运动时同步调整腿部关节抵消反作用力

### 关键待办
1. 固定 G1 躯干或添加平衡控制
2. 在 `right_wrist_yaw_link` 上添加笔的几何体（修改 XML 或在 Python 中动态添加）
3. 实现正逆运动学，将笔尖轨迹映射为关节角度
4. 规划中文笔画轨迹
5. 离屏渲染录制视频

---

## 仓库

```
远程: git@github.com:YaYun259/robot_sim.git
本地: ~/robot_sim/
分支: main
```
