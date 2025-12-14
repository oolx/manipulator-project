from core.interpolat_function import linear_function_plan, cubic_polynomial_plan, quintic_polynomial_plan, trapezoid_plan, trapezoid_sequence
from numpy import float32, float64, array, transpose, concatenate
from matplotlib import pyplot


class LinearPlan:
    def __init__(self, interval, accuracy):
        self.interval = interval
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    def plan(self, DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
        theta_series = list()

        for theta_s, theta_e in zip(DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
            # 时间序列，位置序列，速度序列，加速度序列
            t_arr, theta_arr, w_arr, a_arr = linear_function_plan(theta_s, theta_e, self.interval)
            theta_series.append(theta_arr)

        theta_series = array(theta_series)
        theta_series = transpose(theta_series)
        return theta_series.astype(self.type)

    def test(self, DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
        theta_series = self.plan(DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE)
        # 绘制折线图
        for col in range(theta_series.shape[1]):
            pyplot.plot(theta_series[:, col])
            pyplot.text(theta_series.shape[0] - 1, theta_series[-1, col], f"JOINT {col + 1}")
        pyplot.show()
        return theta_series


class CubicSplinePlan:
    def __init__(self, interval, accuracy):
        self.interval = interval
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    def plan(self, DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
        theta_series = list()

        # 三次多项式轨迹规划
        for theta_s, theta_e in zip(DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
            # 时间序列，位置序列，速度序列，加速度序列
            t_arr, theta_arr, w_arr, a_arr = cubic_polynomial_plan(theta_s, theta_e, self.interval, w_s=0, w_e=0)
            theta_series.append(theta_arr)

        theta_series = array(theta_series)
        theta_series = transpose(theta_series)
        return theta_series.astype(self.type)

    def test(self, DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
        theta_series = self.plan(DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE)
        # 绘制折线图
        for col in range(theta_series.shape[1]):
            pyplot.plot(theta_series[:, col])
            pyplot.text(theta_series.shape[0] - 1, theta_series[-1, col], f"JOINT {col + 1}")
        pyplot.show()
        return theta_series


class QuinticSplinePlan:
    def __init__(self, interval, accuracy):
        self.interval = interval
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    def plan(self, DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE, acc):
        theta_series = list()
        for theta_s, theta_e in zip(DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
            # 各个关节: 时间序列，位置序列，速度序列，加速度序列
            t_arr, theta_arr, w_arr, a_arr = quintic_polynomial_plan(theta_s, theta_e, self.interval, w_s=0, w_e=0, a_s=acc, a_e=-acc)
            theta_series.append(theta_arr)

        theta_series = array(theta_series)
        theta_series = transpose(theta_series)
        return theta_series.astype(self.type)

    def test(self, DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE, acc):
        theta_series = self.plan(DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE, acc)
        # 绘制折线图
        for col in range(theta_series.shape[1]):
            pyplot.plot(theta_series[:, col])
            pyplot.text(theta_series.shape[0] - 1, theta_series[-1, col], f"JOINT {col + 1}")
        pyplot.show()
        return theta_series


class TrapezoidPlan:
    def __init__(self, interval, accuracy):
        self.interval = interval
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    def plan(self, DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
        theta_series = list()
        for theta_s, theta_e in zip(DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
            # 梯形加减速轨迹规划
            w_max, a_max, speed_up_time, uniform_speed_time, slow_up_time = trapezoid_plan(theta_s, theta_e, self.interval, w_s=0, w_e=0)

            # 时间序列，位置序列，速度序列，加速度序列
            t_arr, theta_arr, w_arr, a_arr = trapezoid_sequence(theta_s, theta_e, speed_up_time, uniform_speed_time, slow_up_time)

            theta_series.append(theta_arr)

        theta_series = concatenate(theta_series, axis=0)
        theta_series = transpose(theta_series)

        return theta_series

    def test(self, DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE):
        theta_series = self.plan(DEAFULT_JOINT_ANGLE, TATGET_JOINT_ANGLE)
        # 绘制折线图
        for col in range(theta_series.shape[1]):
            pyplot.plot(theta_series[:, col])
            pyplot.text(theta_series.shape[0] - 1, theta_series[-1, col], f"JOINT {col + 1}")
        pyplot.show()
        return theta_series
