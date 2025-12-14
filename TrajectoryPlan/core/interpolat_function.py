"""
插补函数
"""
from math import pow, asin
from numpy import sin, ceil, zeros_like, float32, linalg, cross, zeros, copy, dot, linspace, append, cos, pi, array, arccos, sqrt
from core.Utilities.transform import Transform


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


# //////////////////////////////圆弧\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
def circlefit3d(point_start, point_mid, point_end):
    """三点法求解空间圆弧的圆心
    @pt0: 圆弧的起点
    @pt1: 圆弧的中间点(任意)
    @pt2: 圆弧的终点
    """
    x0, y0, z0 = point_start.reshape(-1)
    x1, y1, z1 = point_mid.reshape(-1)
    x2, y2, z2 = point_end.reshape(-1)

    # 矩阵A的元素
    A00 = 2 * (x0 - x1)
    A01 = 2 * (y0 - y1)
    A02 = 2 * (z0 - z1)
    A10 = 2 * (x1 - x2)
    A11 = 2 * (y1 - y2)
    A12 = 2 * (z1 - z2)
    bi = 0.25 * (A01 * A12 - A02 * A11)
    bj = 0.25 * (A10 * A02 - A00 * A12)
    A20 = A02 * bi
    A21 = A02 * bj
    A22 = -(A00 * bi + A01 * bj)

    cp0_pwr2 = x0 * x0 + y0 * y0 + z0 * z0  # |CP_0|^2
    cp1_pwr2 = x1 * x1 + y1 * y1 + z1 * z1  # |CP_1|^2
    cp2_pwr2 = x2 * x2 + y2 * y2 + z2 * z2  # |CP_2|^2

    B0 = cp0_pwr2 - cp1_pwr2
    B1 = cp1_pwr2 - cp2_pwr2
    B2 = A20 * x0 + A21 * y0 + A22 * z0

    ret = True  # 圆心是否被正确的求解
    C = zeros_like(point_start)  # 圆心坐标
    R = 0  # 圆弧的半径
    try:
        if z0 == z1 and z1 == z2:
            # 平面圆弧-圆弧在X-Y平面上
            A = float32([
                [A00, A01],
                [A10, A11]])
            B = float32([B0, B1]).reshape((-1, 1))
            xc, yc = linalg.inv(A).dot(B).reshape(-1)
            C[0][0] = xc
            C[1][0] = yc
            C[2][0] = z0
        elif x0 == x1 and x1 == x2:
            # 平面圆弧-圆弧在Y-Z平面上
            A = float32([
                [A11, A12],
                [A21, A22]])
            B = float32([B0, B1]).reshape((-1, 1))
            yc, zc = linalg.inv(A).dot(B).reshape(-1)
            C[0][0] = x0
            C[1][0] = yc
            C[2][0] = zc
        elif y0 == y1 and y1 == y2:
            # 平面圆弧-圆弧在X-Z平面上
            A = float32([
                [A00, A02],
                [A20, A22]])
            B = float32([B0, B1]).reshape((-1, 1))
            xc, zc = linalg.inv(A).dot(B).reshape(-1)
            C[0][0] = xc
            C[1][0] = y0
            C[2][0] = zc
        else:
            # 空间圆弧
            A = float32([
                [A00, A01, A02],
                [A10, A11, A12],
                [A20, A21, A22]])
            B = float32([B0, B1, B2]).reshape((-1, 1))
            C = linalg.inv(A).dot(B)
        # 求解半径
        R = sqrt(pow(x0 - C[0][0], 2) + pow(y0 - C[1][0], 2) + pow(z0 - C[2][0], 2))
    except linalg.LinAlgError as e:
        ret = False
        print("Error: " + str(e))
    except Exception as e:
        print(e)
    return ret, (C, R)


def calc_arc_angle(point_start, point_mid, point_end):
    """通过空间圆弧上的三个点计算圆心角"""
    ret, (C, R) = circlefit3d(point_start, point_mid, point_end)  # 三点法 确定半径
    if not ret:
        return False, None
    CP0 = point_start - C
    P0P1 = point_mid - point_start
    P1P2 = point_end - point_mid
    P0P2 = point_end - point_start
    d = linalg.norm(P0P2)  # d = |P0P2|
    n = cross(P0P1.reshape(1, -1), P1P2.reshape(1, -1)).reshape(-1, 1)  # 平面法向量
    n1 = cross(CP0.reshape(1, -1), P0P2.reshape(1, -1)).reshape(-1, 1)  # 平面法向量2

    # 判断n与n1是否同向
    H = (n.reshape(-1)).dot(n1.reshape(-1))
    if H >= 0:
        theta = 2 * asin(d / (2 * R))
    else:
        theta = 2 * pi - 2 * asin(d / (2 * R))
    return True, theta


def arc_plan(point_start, point_mid, point_end, delta_t, interval):
    """
    圆弧轨迹规划
    @param point_start:
    @param point_mid:
    @param point_end:
    @param delta_t:
    @param interval:
    @return:
    """
    point_start = float32(point_start).reshape((-1, 1))
    point_mid = float32(point_mid).reshape((-1, 1))
    point_end = float32(point_end).reshape((-1, 1))

    # 计算平面法向量
    # 计算平面法向量
    P0P1 = point_mid - point_start
    P1P2 = point_end - point_mid
    n = cross(P0P1.reshape(1, -1), P1P2.reshape(1, -1)).reshape(-1, 1)

    # 计算圆心坐标与半径
    ret, (OC, R) = circlefit3d(point_start, point_mid, point_end)

    # 计算圆心角(弧度)
    ret, theta = calc_arc_angle(point_start, point_mid, point_end)

    F = (delta_t / interval) / 200
    # 计算步进角(弧度)
    delta = 2 * asin(F * delta_t / (2 * R))

    # 计算迭代次数
    N = int(theta / delta) + 1

    # 存放插补点坐标
    x_arr = zeros(N + 1)
    y_arr = zeros(N + 1)
    z_arr = zeros(N + 1)
    # 填入起点
    x_arr[0], y_arr[0], z_arr[0] = point_start.reshape(-1)

    # 计算常量
    E = (F * delta_t) / (R * linalg.norm(n))
    G = 1 / sqrt(1 + pow(F * delta_t / R, 2))

    # 通过迭代进行插补
    OPi = copy(point_start)
    for i in range(1, N):
        CPi = OPi - OC
        OPi = OC + G * (CPi + E * cross(n.reshape(1, -1), CPi.reshape(1, -1)).reshape(-1, 1))
        x_arr[i], y_arr[i], z_arr[i] = OPi.reshape(-1)

    # 填入终点
    x_arr[-1], y_arr[-1], z_arr[-1] = point_end.reshape(-1)
    # 返回中间点列表
    waypoints = [[x_arr[i], y_arr[i], z_arr[i]] for i in range(len(x_arr))]
    return waypoints


# //////////////////////////////三次样条\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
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


def cubic_spline_param(theta_list, t_list, w_s=0.0, w_e=0.0):
    """
    三次样条参数求解
    @param theta_list:
    @param t_list:
    @param w_s:
    @param w_e:
    @return:
    """

    if len(theta_list) != len(t_list):
        print("输入数据维度不匹配")
        return None, None

    # 多项式段数
    N = len(theta_list) - 1
    # 将t_list转换为delta_t_list
    delta_t_list = []
    for i in range(1, N + 1):
        delta_t = t_list[i] - t_list[i - 1]
        delta_t_list.append(delta_t)
    # 求解矩阵
    theta_s = theta_list[0]
    theta_e = theta_list[-1]
    # - 构造Y向量
    Y = [theta_s, theta_e, w_s, w_e]
    for i in range(1, N):
        theta_i = theta_list[i]
        Y += [theta_i, theta_i, 0.0, 0.0]
    Y = float32(Y).reshape((4 * N, 1))
    # - 构造A矩阵
    A = zeros((4 * N, 4 * N))
    #  填写矩阵第一行
    A[0, 0] = 1.0
    # 填写矩阵第二行
    delta_t_n = delta_t_list[-1]
    delta_t_n_pw2 = delta_t_n * delta_t_n
    delta_t_n_pw3 = delta_t_n_pw2 * delta_t_n
    A[1, -4:] = 1.0, delta_t_n, delta_t_n_pw2, delta_t_n_pw3
    # 填写矩阵第三行
    A[2, 1] = 1.0
    # 填写矩阵第四行
    A[3, -3:] = 1.0, 2 * delta_t_n, 3 * delta_t_n_pw2
    # 按照模板填写
    for i in range(1, N):
        # 行号起始索引
        row_i = i * 4
        # 列索引
        colum_i = (i - 1) * 4
        # 获取时间间隔 delta_t_i
        delta_t = delta_t_list[i - 1]
        delta_t_pw2 = delta_t * delta_t
        delta_t_pw3 = delta_t_pw2 * delta_t
        # 局部第一行
        A[row_i, colum_i:colum_i + 4] = 1.0, delta_t, delta_t_pw2, delta_t_pw3
        # 局部第二行
        A[row_i + 1, colum_i + 4] = 1.0
        # 局部第三行
        A[row_i + 2, colum_i + 1:colum_i + 6] = 1.0, 2.0 * delta_t, 3 * delta_t_pw2, 0.0, -1.0
        # 局部第四行
        A[row_i + 3, colum_i + 2:colum_i + 7] = 2.0, 6.0 * delta_t, 0.0, 0.0, -2.0
    # 求解向量X
    X = dot(linalg.inv(A), Y)
    # 转换为多项式参数列表
    # 维度为N*4, 每一行都是一个多项式的参数
    a_list = X.reshape((N, 4))
    return delta_t_list, a_list


def cubic_spline_plan(theta_list, t_list, w_s=0.0, w_e=0.0, delta_t=0.001):
    """
    单轴三次样条轨迹规划
    @param theta_list:
    @param t_list:
    @param w_s:
    @param w_e:
    @param delta_t:
    @return:
    """
    # 序列
    t_arr = []
    theta_arr = []
    w_arr = []
    a_arr = []
    # 求解参数
    delta_t_list, a_list = cubic_spline_param(theta_list, t_list=t_list, w_s=w_s, w_e=w_e)
    # 构造全局时刻
    if t_list is None:
        t_list = [0.0]
        for delta_t_i in delta_t_list:
            t_i = t_list[-1] + delta_t_i
            t_list.append(t_i)
    # 生成轨迹
    n_segments = len(delta_t_list)
    for i_seg in range(1, n_segments + 1):
        # 获取起始段时间戳
        t_s = t_list[i_seg - 1]
        # 遍历不同的规划段
        delta_t_i = delta_t_list[i_seg - 1]  # 时间段间隔
        # 获取三次多项式的系数
        a0, a1, a2, a3 = a_list[i_seg - 1, :]
        # 计算点数
        n_points = int(ceil(delta_t_i / delta_t))
        for i in range(n_points):
            t = delta_t_i * i / n_points
            theta, w, a = cubic_polynomial(a0, a1, a2, a3, t)
            t_arr.append(t_s + t)
            theta_arr.append(theta)
            w_arr.append(w)
            a_arr.append(a)

    return t_arr, theta_arr, w_arr, a_arr


def multiaxis_cubic_spline_plan(point_set, t_list, w_s=0.0, w_e=0.0, delta_t=0.001):
    """
    多轴三次样条轨迹规划
    @param point_set:
    @param t_list:
    @param w_s:
    @param w_e:
    @param delta_t:
    @return:
    """
    # 转置
    point_set = list(map(list, zip(*point_set)))

    # 轨迹点
    waypoints = list()

    for axis_point in point_set:
        # 单轴的三次样条轨迹规划
        # 时间序列 位置序列 速度序列 加速度序列
        t_arr, theta_arr, w_arr, a_arr = cubic_spline_plan(axis_point, t_list, w_s, w_e, delta_t)

        # 将单轴位置序列添加到轨迹点列表
        waypoints.append(theta_arr)

    # 再次进行转置
    waypoints = list(map(list, zip(*waypoints)))

    return waypoints


# ////////////////////////////椭圆曲线\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
def ellipse_function(a, b, n):
    """
    椭圆函数
    @param a:
    @param b:
    @param n:
    @return:
    """
    t = linspace(0, 2 * pi, 2 * n)
    x = a * cos(t)
    y = b * sin(t)

    return x, y, t


def ellipse_interpolat(starting_point, a, b, n):
    """
    椭圆曲线插补
    @param starting_point:
    @param a:
    @param b:
    @param n:
    @return:
    """
    x, y, z = starting_point
    interpolat_x, interpolat_y, t = ellipse_function(a, b, n)
    x = interpolat_x + x
    y = interpolat_y + y
    z = array([z for _ in range(2 * n)])
    return x, y, z


# ////////////////////////////螺旋曲线\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
def helical_function(n, bore, rad, d):
    """
    螺旋函数
    @param n: 插值点数
    @param bore: 内圆半径
    @param rad: 扩散半径
    @param d: 采样率 例采样率0.05：1/0.05=20(一圈20个点)，一共n（200）个点，一共转10圈
    @return:
    """
    # 序列生成器
    t = linspace(0, 2 * n, 2 * n) * d
    """
    start -> Starting point (included) of the rangestart ->范围的起点（包括）
    end -> Endpoint (included) of the rangeend ->范围的端点（包括）
    num -> Total number of points in the sequencenum >序列中的总点数
    """
    inv = append(t[:n], t[:n][::-1])
    r = rad * inv + bore
    x = r * cos(2 * pi * t)
    y = r * sin(2 * pi * t)
    return x, y, t


def helical_interpolat(starting_point, n, bore, rad, d):
    """
    螺旋曲线插补
    @param starting_point:
    @param n:
    @param bore:
    @param rad:
    @param d:
    @return:
    """
    x, y, z = starting_point
    interpolat_x, interpolat_y, t = helical_function(n, bore, rad, d)
    x = interpolat_x + x
    y = interpolat_y + y
    z = array([z for _ in range(2 * n)])
    return x, y, z


# ////////////////////////////圆曲线\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
def circular_function(rad, n):
    """
    圆函数
    @param rad:
    @param n:
    @return:
    """
    t = linspace(0, 2 * pi, 2 * n)
    x = rad * cos(t)
    y = rad * sin(t)
    return x, y, t


def circular_interpolat(starting_point, rad, n):
    """
    空间圆插补
    @param starting_point:
    @param rad:
    @param n:
    @return:
    """
    x, y, z = starting_point
    interpolat_x, interpolat_y, t = circular_function(rad, n)
    x = interpolat_x + x
    y = interpolat_y + y
    z = array([z for _ in range(2 * n)])
    return x, y, z


# ////////////////////////////四元数插值\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
def angle_diff(q1, q2, is_short_path=True):
    """
    四元数之间的角度差(超球面)
    :param q1: 四元数1
    :param q2: 四元数2
    :param is_short_path: 是否求解最短路径
    - True: theta in [0, pi/2]
    - False: theta in [0, pi]
    :return:
    注: 3维刚体下对应的旋转角度为2*theta
    """

    is_q_reverse = False
    # 将二者进行规范化
    q1_unit = q1.unit()
    q2_unit = q2.unit()
    # 计算cos(theta)
    cos_theta = q1_unit.dot(q2_unit)
    # 因为双倍覆盖的原因 q跟-q在超球面相位差为pi
    # 但是本质上 q跟-q指代的是同一个旋转
    # 此时需要反转其中一个四元数
    if is_short_path and cos_theta < 0:
        # is_short_path为真，强制约定了cos_theta > 0
        cos_theta *= -1
        is_q_reverse = True  # 反转其中一个四元数
    # q2_unit = -1.0 * q2_unit
    # cos_theta = q1_unit.dot(q2_unit)
    # Arccos函数值域为[0, pi]
    # 当cos_theta > 0时, theta的取值范围为 [0, pi/2]
    # print(f"cos_theta={cos_theta}")
    # 约束下cos_theta的取值范围
    cos_theta = min(max(-1.0, cos_theta), 1.0)
    theta = arccos(cos_theta)
    # 四元数角度差theta， 对应刚体空间中的角度2*theta
    return theta, is_q_reverse


def interpolation_lerp(q1, q2, n_segment, is_short_path=True, t_list=None):
    """
    线性插值
    :param q1: 四元数1
    :param q2: 四元数2
    :param n_segment: 插值段
    :param is_short_path: 是否求解最短路径
    - True: theta in [0, pi/2]
    - False: theta in [0, pi]
    :param t_list: 时间序列 t \in [0, 1],
            如果不指定t_list则按照n_segment等比例生成t_list
    :return:
    """

    n_segment = int(n_segment)

    # 计算四元数在两个超球面上的夹角
    theta, is_q_reverse = angle_diff(q1, q2, is_short_path=is_short_path)
    if is_q_reverse:
        # 将q2取反
        q2 = q2.reverse()
    # 线性插值
    q_list = list()

    # 如果不指定t_list则按照n_segment等比例生成t_list
    if t_list is None:
        t_list = [i_segment / n_segment for i_segment in range(n_segment + 1)]

    # n = 10
    # # 加密两边极点（对轨迹的一种修正）
    # head = t_list[1] - t_list[0]
    # hail = t_list[-1] - t_list[-2]
    # head = [(i / n) * head + t_list[0] for i in range(n + 1)]
    # hail = [(i / n) * hail + t_list[-2] for i in range(n + 1)]
    # t_list = head + t_list[2:-2] + hail

    for t in t_list:
        qt = (1 - t) * q1 + t * q2
        q_list.append(qt)

    return q_list


def interpolation_nlerp(q1, q2, n_segment, is_short_path=True, t_list=None):
    """
    正规划化线性插值
    :param q1: 四元数1
    :param q2: 四元数2
    :param n_segment: 插值段
    :param is_short_path: 是否求解最短路径
    - True: theta in [0, pi/2]
    - False: theta in [0, pi]
    :param t_list: 时间序列 t \in [0, 1],
        如果不指定t_list则按照n_segment等比例生成t_list
    :return:
    """
    # 线性插值
    q_list = interpolation_lerp(q1, q2, n_segment, is_short_path=is_short_path, t_list=t_list)
    # 规范化
    return [q.unit() for q in q_list]


def interpolation_slerp(q1, q2, n_segment, is_short_path=True, t_list=None):
    """
    球面线性插值
    :param q1: 四元数1
    :param q2: 四元数1
    :param n_segment: 插值段
    :param is_short_path: 是否求解最短路径
    - True: theta in [0, pi/2]
    - False: theta in [0, pi]
    :param t_list: 时间序列 t \in [0, 1],
        如果不指定t_list则按照n_segment等比例生成t_list
    :return:
    """

    # 计算四元数在两个超球面上的夹角
    theta, is_q_reverse = angle_diff(q1, q2, is_short_path=is_short_path)

    # 归一化
    q1 = q1.unit()
    q2 = q2.unit()
    # print(f"q2_unit={q2}")
    # 检查夹角是否过小，如非常小则改用线性插值替换
    if q1.dot(q2) >= 0.9995:
        return interpolation_nlerp(q1, q2, n_segment, is_short_path=True, t_list=t_list)

    if is_q_reverse:
        # 将q2取反
        q2 = q2.reverse()
    # 插值
    q_list = list()
    if t_list is None:
        # 生成等距的t_list
        t_list = [i_segment / n_segment for i_segment in range(n_segment + 1)]

    sin_theta_inv = 1.0 / sin(theta)
    for t in t_list:
        # Slerp插值
        qt = sin_theta_inv * ((sin((1 - t) * theta)) * q1 + (sin(t * theta)) * q2)
        # 规范化
        qt = qt.unit()
        # 追加到列表
        q_list.append(qt)
    return q_list


def interpolation_cone(n, radius, base=None):
    """

    @param n:
    @param radius:
    @param base: [roll, pitch, yaw]
    @return:
    """

    angles = linspace(0, 2 * pi, n)

    normals = list()
    for angle in angles:
        # normal = array([cos(angle), sin(angle), tan(cone_angle)])

        normal = array([radius * cos(angle), radius * sin(angle), 1])

        # 长度归一化
        # normal = normal / linalg.norm(normal)

        # 方向取反
        normal = normal * -1

        normals.append(normal)

    rxyz_list = Transform.normal2eular(normals, base)

    return rxyz_list


def to_rmat(q):
    """转换为旋转矩阵"""
    q_unit = q.unit()
    q0, q1, q2, q3 = q_unit.wxyz()
    q1_pw2_2 = 2.0 * q1 * q1
    q2_pw2_2 = 2.0 * q2 * q2
    q3_pw2_2 = 2.0 * q3 * q3
    q0_q1_2 = 2.0 * q0 * q1
    q0_q2_2 = 2.0 * q0 * q2
    q0_q3_2 = 2.0 * q0 * q3
    q1_q2_2 = 2.0 * q1 * q2
    q2_q3_2 = 2.0 * q2 * q3
    q1_q3_2 = 2.0 * q1 * q3
    return float32([
        [1 - q2_pw2_2 - q3_pw2_2, q1_q2_2 - q0_q3_2, q1_q3_2 + q0_q2_2],
        [q1_q2_2 + q0_q3_2, 1 - q1_pw2_2 - q3_pw2_2, q2_q3_2 - q0_q1_2],
        [q1_q3_2 - q0_q2_2, q2_q3_2 + q0_q1_2, 1 - q1_pw2_2 - q2_pw2_2]
    ])


def set_rotation_matrix(rmat):
    """设置旋转矩阵"""
    rmat = copy(rmat)
    # 同步更新欧拉角
    roll, pitch, yaw = Transform.rmat2euler(rmat)

    return roll, pitch, yaw
