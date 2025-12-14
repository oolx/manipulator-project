import pybullet
from math import pi
from pybulle_simulation.function import set_wrist_pose
# from pybulle_simulation.function import Draw
import os
import pybullet_data
from time import sleep
from pybulle_simulation.MotionAPI import linear_move
from datetime import datetime

# 工具默认位置
WRIST_DEFAULT_POSITION = [600, 300, 400]
# 工具默认欧垃角
WRIST_DEFAULT_EULER_ANGLE = [pi, 0, 0]
# 工具默认关节角度
ARM_DEAFULT_JOINT_ANGLE = [0, -pi / 2, pi / 2, 0, 0, 0]

# URDF模型
ROBOT_URDF_PATH = "./pybulle_simulation/model/urdf/ur5e.urdf"
control_joints = ["shoulder_pan_joint", "shoulder_lift_joint", "elbow_joint", "wrist_1_joint",
                  "wrist_2_joint", "wrist_3_joint"]


class SimulateRobot:
    def __init__(self):
        self.default_position = [*WRIST_DEFAULT_POSITION, *WRIST_DEFAULT_EULER_ANGLE]
        # 力控状态，True为开启，False为关闭
        self.force_control_status = False

        # 正在运动状态
        self.is_in_pos_flag = False

        # 暂停状态，True为开启，False为关闭
        self.pause_flag = False

        # 退出运行状态，True为开启，False为关闭
        self.abort_flag = False

        # 假设六维力,每个维度都可以设置是否启用，阻尼力，恒力，法相追踪，回弹力
        self.force = {0: [0, 0, 0, 0, 0], 1: [0, 0, 0, 0, 0], 2: [0, 0, 0, 0, 0], 3: [0, 0, 0, 0, 0], 4: [0, 0, 0, 0, 0], 5: [0, 0, 0, 0, 0]}

        # 力控数据
        self.force_time_data = dict()
        self.force_time_data['time'] = []
        self.force_time_data['value'] = []

    def get_tcp_position(self):
        linkstate = pybullet.getLinkState(self.robot, 8, computeForwardKinematics=True)
        position, orientation = linkstate[0], linkstate[1]
        roll, pitch, yaw = pybullet.getEulerFromQuaternion(orientation)
        position = [value * 1000 for value in position] + [roll, pitch, yaw]

        return position

    def is_in_pos(self):
        """

        @return: 0为正在运行，1为在运动
        """
        if self.is_in_pos_flag:
            return 0
        else:
            return 1

    def open_mechanical(self):
        # 连接物理引擎
        _ = pybullet.connect(pybullet.GUI)

        # 渲染逻辑
        pybullet.configureDebugVisualizer(pybullet.COV_ENABLE_RENDERING, 0)
        # 设置环境重力加速度
        pybullet.setGravity(0, 0, -10)
        pybullet.setRealTimeSimulation(True)
        # 取消两侧控件
        pybullet.configureDebugVisualizer(pybullet.COV_ENABLE_GUI, 0)
        # 取消使用集显来渲染
        pybullet.configureDebugVisualizer(pybullet.COV_ENABLE_TINY_RENDERER, 0)

        plane_id = pybullet.loadURDF(os.path.join(pybullet_data.getDataPath(), "plane.urdf"))

        flags = pybullet.URDF_USE_SELF_COLLISION  # 自碰撞检测标志位
        self.robot = pybullet.loadURDF(ROBOT_URDF_PATH, [0, 0, 0], [0, 0, 0, 1], flags=flags)
        self.joint_info = dict()
        joint_type_list = ["REVOLUTE", "PRISMATIC", "SPHERICAL", "PLANAR", "FIXED"]
        for i in range(pybullet.getNumJoints(self.robot)):
            info_dict = dict()

            info = pybullet.getJointInfo(self.robot, i)
            name = info[1].decode("utf-8")
            info_dict.setdefault("id", info[0])
            info_dict.setdefault("name", name)
            info_dict.setdefault("type", joint_type_list[info[2]])
            info_dict.setdefault("lowerLimit", info[8])
            info_dict.setdefault("upperLimit", info[9])
            info_dict.setdefault("maxForce", info[10])
            info_dict.setdefault("maxVelocity", info[11])
            controllable = True if name in control_joints else False
            info_dict.setdefault("controllable", controllable)
            if info_dict["type"] == "REVOLUTE":
                # 控制单个旋转关节的速度
                # 设置机器人关节角度， 电机随着仿真逐步运动到对应的位置
                # 控制模式: VELOCITY_CONTROL 速度控制
                # 目标速度:  0.0
                pybullet.setJointMotorControl2(self.robot, info_dict["id"], pybullet.VELOCITY_CONTROL, targetVelocity=0,
                                               force=0)
            self.joint_info.setdefault(name, info_dict)

        # 仿真视觉
        location, _ = pybullet.getBasePositionAndOrientation(self.robot)
        pybullet.resetDebugVisualizerCamera(
            cameraDistance=1.3,
            cameraYaw=135,
            cameraPitch=-40,
            cameraTargetPosition=location
        )
        pybullet.configureDebugVisualizer(pybullet.COV_ENABLE_RENDERING, 1)

        # 设置初始位姿
        return_angles = set_wrist_pose(pybullet, self.robot, self.joint_info, control_joints, position=WRIST_DEFAULT_POSITION,
                                       euler_angle=WRIST_DEFAULT_EULER_ANGLE)

        sleep(1)

    def close_mechanical(self):
        _ = pybullet.disconnect()

    def set_speed_multiplier(self):
        pass

    def move(self, end_pos, move_mode=None, is_block=None, speed=50, acc=None, tol=None):
        # 是否在暂停运动
        if not self.pause_flag:
            self.is_in_pos_flag = True
            ret = linear_move(pybullet, self.robot, self.joint_info, control_joints, end_pos, speed)
            self.is_in_pos_flag = False
            return ret
        else:
            while self.pause_flag:
                pass

    def servo_move(self, end_pos):
        return_angles = set_wrist_pose(pybullet, self.robot, self.joint_info, control_joints, position=end_pos[:3], euler_angle=end_pos[3:])

    def pause(self):
        self.pause_flag = True

    def resume(self):
        self.pause_flag = False

    def abort(self):
        self.abort_flag = True

    def init_force_control(self, axis, ftUser=40, ftConstan=0, ftNormalTrac=0, ftReboundFK=5):
        self.force_control_status = True
        self.force[axis] = [1, ftUser, ftConstan, ftNormalTrac, ftReboundFK]

    def close_force_control(self):
        self.force_control_status = False

    def giving_force(self, axis, applied_force, n, duration):
        opt, ftUser, ftConstan, ftNormalTrac, ftReboundFK = self.force[axis]

        self.force[axis] = [1, ftUser, ftConstan, 0, 0]

        for i in range(1, n + 1):
            self.force[axis] = [1, ftUser, ftConstan + i * (applied_force - ftConstan) / n, 0, 0]
            sleep(duration / n)

    def revoke_force(self, axis, applied_force, n, duration):

        opt, ftUser, ftConstan, ftNormalTrac, ftReboundFK = self.force[axis]

        for i in range(1, n + 1):
            self.force[axis] = [1, ftUser, ftConstan + i * (applied_force - ftConstan) / n, 0, 0]
            sleep(duration / n)

        self.force[axis] = [1, ftUser, applied_force, 0, 0]

        sleep(1)

    def timing_update_force_data(self, second):
        print("机器人正在定时获取力数据")
        self.force_time_data['time'] = []
        self.force_time_data['value'] = []
        while True:
            if self.force_control_status:
                data = self.force[2]

                self.force_time_data['time'].append(datetime.now().strftime("%H:%M:%S"))
                # 恒力
                self.force_time_data['value'].append(data[2])

                # if len(self.force_time_data['time']) > 5:
                #     self.force_time_data['time'].pop(0)
                #     self.force_time_data['value'].pop(0)

                sleep(second)
            else:
                break
