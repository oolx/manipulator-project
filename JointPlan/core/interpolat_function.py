from numpy import ceil, float64, sqrt

"""
线性函数轨迹规划
"""


def linear_function(a0, a1, t):
    """
    线性函数
    :param a0:
    :param a1:
    :param t:
    :return:角度变化 速度 加速度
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


def linear_function_plan(theta_s, theta_e, delta_t, interval=0.001):
    """
    线性函数轨迹规划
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


"""
三次多项式轨迹规划
"""


def cubic_polynomial(a0, a1, a2, a3, t):
    """
    三次多项式
    :param a0:
    :param a1:
    :param a2:
    :param a3:
    :param t:
    :return:
    """

    t_pw2 = t * t
    t_pw3 = t_pw2 * t
    # 求解位置
    theta = a0 + a1 * t + a2 * t_pw2 + a3 * t_pw3
    # 求解速度
    w = a1 + 2 * a2 * t + 3 * a3 * t_pw2
    # 求解加速度
    a = 2 * a2 + 6 * a3 * t
    return theta, w, a


def cubic_polynomial_param(theta_s, theta_e, t_target, w_s=0.0, w_e=0.0):
    """
    求解三次多项式参数
    :param theta_s:
    :param theta_e:
    :param t_target:
    :param w_s:
    :param w_e:
    :return:
    """
    # 中间变量
    delta_theta = theta_e - theta_s
    t = t_target
    t_pw2 = t * t
    t_pw3 = t_pw2 * t
    # 求解系数
    a0 = theta_s
    a1 = w_s
    a2 = (3 * delta_theta - (2 * w_s + w_e) * t) / t_pw2
    a3 = (-2 * delta_theta + (w_s + w_e) * t) / t_pw3
    return a0, a1, a2, a3


def cubic_polynomial_plan(theta_s, theta_e, t_target, w_s=0.0, w_e=0.0, delta_t=0.001):
    """
    三次样条轨迹规划
    :param theta_s:
    :param theta_e:
    :param t_target:
    :param w_s:
    :param w_e:
    :param delta_t:
    :return:
    """
    # 序列
    t_arr = []
    theta_arr = []
    w_arr = []
    a_arr = []
    # 计算三次多项式的系数
    a0, a1, a2, a3 = cubic_polynomial_param(theta_s, theta_e, t_target, w_s=w_s, w_e=w_e)
    # 计算点数
    n_points = int(ceil(t_target / delta_t))
    for i in range(n_points + 1):
        t = t_target * i / n_points
        theta, w, a = cubic_polynomial(a0, a1, a2, a3, t)
        t_arr.append(t)
        theta_arr.append(theta)
        w_arr.append(w)
        a_arr.append(a)
    return t_arr, theta_arr, w_arr, a_arr


"""
五次多项式轨迹规划
"""


def quintic_polynomial(a0, a1, a2, a3, a4, a5, t):
    """
    五次多项式
    :param a0:
    :param a1:
    :param a2:
    :param a3:
    :param a4:
    :param a5:
    :param t:
    :return:
    """
    t_pw2 = t * t
    t_pw3 = t_pw2 * t
    t_pw4 = t_pw3 * t
    t_pw5 = t_pw4 * t
    # 求解位置
    theta = a0 + a1 * t + a2 * t_pw2 + a3 * t_pw3 + a4 * t_pw4 + a5 * t_pw5
    # 求解速度
    w = a1 + 2 * a2 * t + 3 * a3 * t_pw2 + 4 * a4 * t_pw3 + 5 * a5 * t_pw4
    # 求解加速度
    a = 2 * a2 + 6 * a3 * t + 12 * a4 * t_pw2 + 20 * a5 * t_pw3
    return theta, w, a


def quintic_polynomial_param(theta_s, theta_e, t_target, w_s=0.0, w_e=0.0, a_s=0.0, a_e=0.0):
    """
    求解五次多项式参数
    :param theta_s:
    :param theta_e:
    :param t_target:
    :param w_s:
    :param w_e:
    :param a_s:
    :param a_e:
    :return:
    """
    # 中间变量
    dtheta = theta_e - theta_s
    t = t_target
    t_pw2 = t * t
    t_pw3 = t_pw2 * t
    t_pw4 = t_pw3 * t
    t_pw5 = t_pw4 * t
    # 求解系数
    a0 = theta_s
    a1 = w_s
    a2 = 0.5 * a_s
    a3 = (20 * dtheta - (12 * w_s + 8 * w_e) * t - (3 * a_s - a_e) * t_pw2) / (2 * t_pw3)
    a4 = (-30 * dtheta + (16 * w_s + 14 * w_e) * t + (3 * a_s - 2 * a_e) * t_pw2) / (2 * t_pw4)
    a5 = (12 * dtheta - 6 * (w_s + w_e) * t + (-a_s + a_e) * t_pw2) / (2 * t_pw5)
    return a0, a1, a2, a3, a4, a5


def quintic_polynomial_plan(theta_s, theta_e, t_target, w_s=0.0, w_e=0.0, a_s=0.0, a_e=0.0, delta_t=0.001):
    """
    五次样条轨迹规划
    :param theta_s:
    :param theta_e:
    :param t_target:
    :param w_s:
    :param w_e:
    :param a_s:
    :param a_e:
    :param delta_t:
    :return:
    """
    # 序列
    t_arr = []
    theta_arr = []
    w_arr = []
    a_arr = []
    # 计算五次多项式的系数
    a0, a1, a2, a3, a4, a5 = quintic_polynomial_param(theta_s, theta_e, t_target, w_s=w_s, w_e=w_e, a_s=a_s, a_e=a_e)
    # 计算点数
    n_points = int(ceil(t_target / delta_t))
    for i in range(n_points + 1):
        t = t_target * i / n_points
        theta, w, a = quintic_polynomial(a0, a1, a2, a3, a4, a5, t)
        t_arr.append(t)
        theta_arr.append(theta)
        w_arr.append(w)
        a_arr.append(a)
    return t_arr, theta_arr, w_arr, a_arr


"""
T型轨迹规划
"""

# 电机常量定义
REF_MAX_A = 2600.0  # 电机旋转时的最大角加速度 °/s^2
REF_MAX_W = 195.0  # 电机最大的转速 °/s


def trapezoid_sequence(theta_s, theta_e, speed_up_time, uniform_speed_time, slow_up_time, w_s=0.0, w_e=0.0,
                       w_max=REF_MAX_W, a_max=REF_MAX_A, start_time=0.0,
                       delta_t=0.001):
    """
    生成梯形轨迹规划的序列
    @param theta_s:
    @param theta_e:
    @param speed_up_time:
    @param uniform_speed_time:
    @param slow_up_time:
    @param w_s:
    @param w_e:
    @param w_max:
    @param a_max:
    @param start_time:
    @param delta_t:
    @return:时间序列，位置序列，速度序列，加速度序列
    """
    # 生成关键时刻的时间戳
    t1 = start_time + speed_up_time
    t2 = t1 + uniform_speed_time
    t3 = t2 + slow_up_time
    # 序列数据
    t_arr = []  # 时间
    a_arr = []  # 加速度 a
    w_arr = []  # 转速 w
    theta_arr = []  # 位置(角度) theta
    # 关键帧
    theta_t1 = theta_s + w_s * speed_up_time + 0.5 * a_max * speed_up_time ** 2
    theta_t2 = theta_t1 + w_max * uniform_speed_time

    # 点数
    point_num = int(ceil(t3 / delta_t))
    if point_num == 0:
        # 没有轨迹
        t_arr = [0]
        theta_arr = [theta_e]
        w_arr = [0]
        a_arr = [0]
        return t_arr, theta_arr, w_arr, a_arr

    for i in range(point_num + 1):
        t = (i / point_num) * t3
        t_arr.append(t)
        if t <= t1:
            # 加速段
            t_local = t
            t_local_pw2 = t_local * t_local
            a_arr.append(a_max)
            w_arr.append(w_s + t_local * a_max)
            theta_arr.append(theta_s + w_s * t_local + 0.5 * a_max * t_local_pw2)
        elif t <= t2:
            # 匀速段
            t_local = t - t1
            a_arr.append(0)
            w_arr.append(w_max)
            theta_arr.append(theta_t1 + w_max * t_local)
        elif t <= t3:
            # 减速段
            t_local = t - t2
            t_local_pw2 = t_local * t_local
            a_arr.append(-a_max)
            w_arr.append(w_max - a_max * t_local)
            theta_arr.append(theta_t2 + w_max * t_local - 0.5 * a_max * t_local_pw2)
        else:
            # 补齐最后一帧
            a_arr.append(0)
            w_arr.append(w_e)
            theta_arr.append(theta_e)
    # 转换时间序列的格式
    t_arr = float64(t_arr) + start_time
    a_arr = float64(a_arr)
    w_arr = float64(w_arr)
    theta_arr = float64(theta_arr)
    # 返回数据

    return t_arr, theta_arr, w_arr, a_arr


def trapezoid_plan_no_cycle(theta_s, theta_e, w_s=0.0, w_e=0.0, w_max=REF_MAX_W, a_max=REF_MAX_A):
    """
    梯形轨迹规划 指定目标位置
    @param theta_s:
    @param theta_e:
    @param w_s:
    @param w_e:
    @param w_max:
    @param a_max:
    @return:
    """
    d_theta = theta_e - theta_s  # 角度位移
    direction = 1 if d_theta > 0 else -1  # 角度方向　是不是由小变大

    # 调整速度与加速度的正负
    a_max = direction * a_max if a_max * direction < 0 else a_max
    w_max = w_max * direction if w_max * direction < 0 else w_max

    # 假设达到最大速度之后的的必需最小角度位移
    # 注:这里其实也说明了, w_s与w_e的正负并不影响最终的角度位移
    need_theta = (0.5 / a_max) * (2 * w_max ** 2 - w_s ** 2 - w_e ** 2)
    # 判断是否存在匀速段
    flag = False  # 是否存在匀速段
    if direction * d_theta > direction * need_theta:
        flag = True  # 存在匀速段, 且可以达到参考最大速度
    else:
        # 不能达到最大的速度, 所以需要重新计算w_max
        w_max = direction * sqrt(d_theta * a_max + 0.5 * (w_s ** 2 + w_e ** 2))
        # 重新计算必需角度位移
        need_theta = (0.5 / a_max) * (2 * w_max ** 2 - w_s ** 2 - w_e ** 2)

    # 计算梯形加减速的每个时间段
    speed_up_time = (w_max - w_s) / a_max
    uniform_speed_time = (d_theta - need_theta) / w_max if flag else 0
    slow_up_time = (w_max - w_e) / a_max

    return w_max, a_max, speed_up_time, uniform_speed_time, slow_up_time


def trapezoid_plan(theta_s, theta_e, t_target, w_s=0.0, w_e=0.0, w_max=REF_MAX_W, a_max=REF_MAX_A):
    """
    梯形轨迹规划算法
    同时指定目标位置与目标周期
    @param theta_s:
    @param theta_e:
    @param t_target:
    @param w_s:
    @param w_e:
    @param w_max:
    @param a_max:
    @return:
    """
    # theta的差值
    dtheta = theta_e - theta_s

    # 首先使用不指定周期的算法计算出所有段的时间并进行判断
    w_max, a_max, speed_up_time, uniform_speed_time, slow_up_time = trapezoid_plan_no_cycle(theta_s, theta_e, w_s=w_s,
                                                                                            w_e=w_e, w_max=w_max,
                                                                                            a_max=a_max)
    total_need_time = speed_up_time + uniform_speed_time + slow_up_time  # 计算总时间
    if total_need_time >= t_target:
        return w_max, a_max, speed_up_time, uniform_speed_time, slow_up_time
    else:
        # 处理情况3,求解一元二次不等式
        a = 1
        b = -(w_s + w_e + t_target * a_max)
        c = 0.5 * (w_s ** 2 + w_e ** 2) + a_max * dtheta
        # 判断等式是否有解
        if (b ** 2 - 4 * a * c) < 0:
            return w_max, a_max, speed_up_time, uniform_speed_time, slow_up_time
        # 求解w_max的两根根
        tmp_v = sqrt(b ** 2 - 4 * a * c)
        w_max_candi_root = [(-b + tmp_v) / (2 * a), (-b - tmp_v) / (2 * a)]  # w_max候选的根

        # 根据绝对值是否满足速度范围以及方向进行筛选
        w_max_candi_root = list(filter(lambda w: abs(w) < REF_MAX_W and w * dtheta >= 0, w_max_candi_root))
        if len(w_max_candi_root) == 0:
            return w_max, a_max, speed_up_time, uniform_speed_time, slow_up_time

        # 重新进行规划与计算
        for candi_w_max in w_max_candi_root:
            candi_speed_up_time = (candi_w_max - w_s) / a_max
            candi_uniform_speed_time = (candi_w_max - w_e) / a_max
            candi_slow_up_time = t_target - (candi_speed_up_time + candi_uniform_speed_time)
            candi_w_e = w_s + (candi_speed_up_time - candi_uniform_speed_time) * a_max
            if candi_slow_up_time >= 0 and candi_w_e == w_e:
                # 合法的组合
                return candi_w_max, a_max, candi_speed_up_time, candi_slow_up_time, candi_uniform_speed_time

        # 如果t12都小于0, 仍然使用算法1的求解结果
        return w_max, a_max, speed_up_time, uniform_speed_time, slow_up_time
