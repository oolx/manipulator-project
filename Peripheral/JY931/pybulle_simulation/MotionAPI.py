from pybulle_simulation.function import set_wrist_pose, get_wrist_pose
from math import sqrt
from time import sleep
from numpy import float64, array
from math import ceil  # 一定要使用math的ceil


# //////////////////////////////线性\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
def linear_function(a0, a1, t):
    """
    线性函数
    :param a0:
    :param a1:
    :param t:
    :return:
    """
    # 求解位置
    theta = a0 + a1 * t
    # 求解速度
    w = a1
    # 求解加速度
    a = 0
    return theta, w, a


def linear_function_param(theta_s, theta_e, delta_t):
    """
    求解线性函数系数
    :param theta_s:
    :param theta_e:
    :param delta_t:
    :return:
    """
    # 中间变量
    delta_theta = theta_e - theta_s
    # 多项式系数
    a0 = theta_s
    a1 = delta_theta / delta_t
    return a0, a1


def linear_plan(theta_s, theta_e, delta_t, interval):
    """
    单轴线性函数轨迹规划
    :param theta_s:
    :param theta_e:
    :param delta_t:
    :param interval:
    :return:
    """
    # 序列
    t_arr = []
    theta_arr = []
    w_arr = []
    a_arr = []
    # 求解线性函数的系数
    a0, a1 = linear_function_param(theta_s, theta_e, delta_t)
    # 计算点数
    n_points = int(ceil(delta_t / interval))
    for i in range(n_points + 1):
        t = delta_t * i / n_points
        theta, w, a = linear_function(a0, a1, t)
        t_arr.append(t)
        theta_arr.append(theta)
        w_arr.append(w)
        a_arr.append(a)

    # 时间序列，位置序列，速度序列，加速度序列
    return t_arr, theta_arr, w_arr, a_arr


def multiaxis_linear_plan(point_start, point_end, delta_t, interval):
    """
    多轴线性函数轨迹规划
    @param point_start:
    @param point_end:
    @param delta_t:
    @param interval:
    @return:
    """
    # 转置
    point_set = [point_start, point_end]
    point_set = list(map(list, zip(*point_set)))

    # 轨迹点
    waypoints = list()

    for axis_point in point_set:
        # 单轴的线性函数轨迹规划
        # 时间序列 位置序列 速度序列 加速度序列
        t_arr, theta_arr, w_arr, a_arr = linear_plan(axis_point[0], axis_point[1], delta_t, interval)
        # 将单轴位置序列添加到轨迹点列表
        waypoints.append(theta_arr)

    # 再次进行转置
    waypoints = list(map(list, zip(*waypoints)))

    return waypoints


# 两点间线性规划
def plan(point_start, point_end, n):
    """
    两点间线性规划
    @param point_start:
    @param point_end:
    @param n:
    @return:
    """
    if len(point_start) != len(point_end):
        print("输入数据维度不匹配")
        return None

    total_waypoints = multiaxis_linear_plan(point_start, point_end, n, 1)

    total_waypoints = array(total_waypoints)
    return total_waypoints.astype(float64)


interval = 0.1


def linear_move(pybullet, robot_id, joint_info, control_joints, target_pose, speed, threshold=10):
    try:
        # 获取当前位姿
        cur_pose = get_wrist_pose(pybullet, robot_id, end_effector_index=8)

        _x, _y, _z = cur_pose.get_position()
        _rx, _ry, _rz = cur_pose.get_euler_angle()

        x, y, z, rx, ry, rz = target_pose

        distance = sqrt((x - _x) ** 2 + (y - _y) ** 2 + (z - _z) ** 2)
        time = distance / speed

        if distance >= threshold:
            n = time / interval
            trajectories = plan([_x, _y, _z, _rx, _ry, _rz], target_pose, n=n)

            for point in trajectories:
                # 设置末端节点位姿并控制机械臂运动
                position = point[:3]
                return_angles = set_wrist_pose(pybullet, robot_id, joint_info, control_joints, position=position,
                                               euler_angle=[rx, ry, rz])
                sleep(interval)
        else:
            return_angles = set_wrist_pose(pybullet, robot_id, joint_info, control_joints, position=[x, y, z],
                                           euler_angle=[rx, ry, rz])
            sleep(interval)

            return 0

    except Exception as e:
        print(e)
        return 1
