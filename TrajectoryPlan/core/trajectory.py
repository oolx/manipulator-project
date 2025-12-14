"""
轨迹规划器
"""
from numpy import float32, float64, array, transpose, concatenate
from math import ceil  # 一定要使用math的ceil
from matplotlib import pyplot
from core.interpolat_function import arc_plan
from core.interpolat_function import helical_interpolat
from core.interpolat_function import ellipse_interpolat
from core.interpolat_function import circular_interpolat
from core.interpolat_function import interpolation_slerp
from core.interpolat_function import interpolation_lerp
from core.interpolat_function import interpolation_nlerp
from core.interpolat_function import interpolation_cone
from core.interpolat_function import multiaxis_cubic_spline_plan
from core.interpolat_function import multiaxis_linear_plan
from core.interpolat_function import set_rotation_matrix
from core.interpolat_function import to_rmat
from core.Utilities.quaternion import Quaternion


# 简单线性规划
class SimpleLinearPlan:
    def __init__(self, accuracy):
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    # 两点间线性规划
    def plan(self, point_start, point_end, n):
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
        return total_waypoints.astype(self.type)

    def test(self, point_start, point_end, n):
        waypoints = self.plan(point_start, point_end, n)
        if waypoints is not None:
            # waypoints = list(map(list, zip(*waypoints)))
            waypoints = transpose(waypoints)

            num_of_axes = len(waypoints)

            if num_of_axes == 2:
                ax = pyplot.axes()
                ax.plot(waypoints[0], waypoints[1])
                ax.scatter(point_start[0], point_start[1], c='r')
                ax.scatter(point_end[0], point_end[1], c='r')

            if num_of_axes == 3:
                ax = pyplot.axes(projection='3d')
                ax.plot(waypoints[0], waypoints[1], waypoints[2], 'gray')
                ax.scatter(point_start[0], point_start[1], point_start[2], c='r')
                ax.scatter(point_end[0], point_end[1], point_end[2], c='r')

            pyplot.show()

        return transpose(waypoints)


# 线性轨迹规划
class LinearPlan:
    def __init__(self, interval, accuracy):
        self.interval = interval
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    # 多点间线性规划
    def plan(self, point_set, t_list):
        """
        多点间线性规划
        @param point_set:
        @param t_list:
        @return:
        """
        if len(point_set) != len(t_list):
            print("输入数据维度不匹配")
            return None

        total_waypoints = list()
        # 两点间可做一次线性规划
        for i in range(1, len(point_set)):
            waypoints = multiaxis_linear_plan(point_set[i - 1], point_set[i], t_list[i] - t_list[i - 1], self.interval)
            total_waypoints.extend(waypoints)

        total_waypoints = array(total_waypoints)
        return total_waypoints.astype(self.type)

    def test(self, point_set, t_list):
        waypoints = self.plan(point_set, t_list)
        if waypoints is not None:
            # waypoints = list(map(list, zip(*waypoints)))
            waypoints = transpose(waypoints)

            num_of_axes = len(waypoints)

            if num_of_axes == 2:
                ax = pyplot.axes()
                ax.plot(waypoints[0], waypoints[1])
                for point in point_set:
                    ax.scatter(point[0], point[1], c='r')

            if num_of_axes == 3:
                ax = pyplot.axes(projection='3d')
                ax.plot(waypoints[0], waypoints[1], waypoints[2], 'gray')
                for point in point_set:
                    ax.scatter(point[0], point[1], point[2], c='r')

            pyplot.show()

        return transpose(waypoints)


# 圆弧轨迹规划（重构，有bug）
class ArcPlan:
    def __init__(self, interval, accuracy):
        self.interval = interval
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    # 圆弧规划（重构，有bug）
    def plan(self, point_set, t_list):
        """
        多点间圆弧规划
        @param point_set:
        @param t_list:
        @return:
        """
        if len(point_set) != len(t_list):
            print("输入数据维度不匹配")
            return None
        total_waypoints = list()
        # 三点间可做一次圆弧曲线规划
        for i in range(3, len(point_set) + 1, 3):
            waypoints = arc_plan(point_set[i - 3], point_set[i - 2], point_set[i - 1],
                                 t_list[i - 1] - t_list[i - 3],
                                 self.interval)
            total_waypoints.extend(waypoints)

        remainder = len(point_set) % 3
        if remainder != 0:
            waypoints = arc_plan(point_set[-3], point_set[-2], point_set[-1], t_list[-3] - t_list[-1],
                                 self.interval)
            start = 0
            for i in range(1, 3 - remainder):
                start = start + t_list[i] - t_list[i - 1]
            start = int(start / self.interval)
            waypoints = waypoints[start:]
            total_waypoints.extend(waypoints)

        return total_waypoints

    def test(self, point_set, t_list):
        waypoints = self.plan(point_set, t_list)

        # waypoints = list(map(list, zip(*waypoints)))
        waypoints = transpose(waypoints)
        ax = pyplot.axes(projection='3d')
        ax.plot(waypoints[0], waypoints[1], waypoints[2])
        for point in point_set:
            ax.scatter(point[0], point[1], point[2], c='r')

        pyplot.show()

        return transpose(waypoints)


# 三次样条轨迹规划
class CubicSplinePlan:
    def __init__(self, interval, accuracy):
        self.interval = interval
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    # 三次样条轨迹规划
    def plan(self, point_set, t_set, w_s=0.0, w_e=0.0):
        """
        多点间三次样条轨迹规划
        @param point_set: [起点，点1，点2，终点]
        @param t_set: [起点对应时刻，点1对应时刻...,终点对应时刻]
        @param w_s: 起点转速
        @param w_e: 终点转速
        @return:
        """
        if len(point_set) != len(t_set):
            print("输入的数据维度不匹配")
            return None
        total_waypoints = list()
        # 四点间可做一次三次样条曲线规划
        t_set_list = list()
        for i in range(ceil((len(t_set) - 1) / 3)):
            if i != ceil((len(t_set) - 1) / 3) - 1:
                t_set_list.append(t_set[i * 3:(i + 1) * 3 + 1])
            else:
                t_set_list.append(t_set[-4:])

        point_set_list = list()
        for i in range(ceil((len(point_set) - 1) / 3)):
            if i != ceil((len(point_set) - 1) / 3) - 1:
                point_set_list.append(point_set[i * 3:(i + 1) * 3 + 1])
            else:
                point_set_list.append(point_set[-4:])

        remainder = len(t_set_list) * 4 - (len(t_set) + len(t_set_list) - 1)
        if remainder == 0:
            for division_points, division_t in zip(point_set_list, t_set_list):
                waypoints = multiaxis_cubic_spline_plan(division_points, division_t, w_s, w_e, self.interval)
                total_waypoints.append(waypoints)
        else:
            for division_points, division_t in zip(point_set_list[:-1], t_set_list[:-1]):
                waypoints = multiaxis_cubic_spline_plan(division_points, division_t, w_s, w_e, self.interval)
                total_waypoints.append(waypoints)
            waypoints = multiaxis_cubic_spline_plan(point_set_list[-1], t_set_list[-1], w_s, w_e, self.interval)
            start = 0
            for i in range(1, remainder + 1):
                start = start + t_set_list[-1][i] - t_set_list[-1][i - 1]
            start = int(start / self.interval)
            waypoints = waypoints[start:]
            total_waypoints.append(waypoints)

        total_waypoints = [i for item in total_waypoints for i in item]
        total_waypoints = array(total_waypoints)
        return total_waypoints.astype(self.type)

    def test(self, point_set, t_list, w_s=0.0, w_e=0.0):
        waypoints = self.plan(point_set, t_list, w_s, w_e)

        waypoints = transpose(waypoints)

        num_of_axes = len(waypoints)

        if num_of_axes == 2:
            ax = pyplot.axes()
            ax.plot(waypoints[0], waypoints[1])
            for point in point_set:
                ax.scatter(point[0], point[1], c='r')

        if num_of_axes == 3:
            ax = pyplot.axes(projection='3d')
            ax.plot(waypoints[0], waypoints[1], waypoints[2], 'gray')
            for point in point_set:
                ax.scatter(point[0], point[1], point[2], c='r')

        pyplot.show()

        return transpose(waypoints)


# 螺旋运动
class HelicalPlan:
    def __init__(self, accuracy):
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    def plan(self, center_point, n, bore, rad, d):
        """

        @param center_point:
        @param n:
        @param bore:
        @param rad:
        @param d:
        @return:
        """
        n = int(ceil(n / 2))
        x, y, z = helical_interpolat(center_point, n, bore, rad, d)
        helical_point_set = [x.tolist(), y.tolist(), z.tolist()]
        helical_point_set = transpose(array(helical_point_set))

        helical_point_set = array(helical_point_set)
        # 最后回到圆心
        # helical_point_set = append(helical_point_set, array([center_point]), axis=0)
        return helical_point_set.astype(self.type)

    def test(self, center_point, n, bore, rad, d):
        waypoints = self.plan(center_point, n, bore, rad, d)

        waypoints = transpose(waypoints)

        ax = pyplot.axes(projection='3d')
        ax.plot(waypoints[0], waypoints[1], waypoints[2], 'gray')

        ax.scatter(center_point[0], center_point[1], center_point[2], c='r')

        pyplot.show()

        return transpose(waypoints)


# 椭圆运动
class EllipsePlan:
    def __init__(self, accuracy):
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    def plan(self, center_point, a, b, n):
        """

        @param center_point:
        @param a:
        @param b:
        @param n:
        @return:
        """
        n = int(ceil(n / 2))
        x, y, z = ellipse_interpolat(center_point, a, b, n)
        ellipse_point_set = [x.tolist(), y.tolist(), z.tolist()]
        ellipse_point_set = transpose(array(ellipse_point_set))

        ellipse_point_set = array(ellipse_point_set)
        # 最后回到圆心
        # ellipse_point_set = append(ellipse_point_set, array([center_point]), axis=0)
        return ellipse_point_set.astype(self.type)

    def test(self, center_point, a, b, n):

        waypoints = self.plan(center_point, a, b, n)

        waypoints = transpose(waypoints)

        ax = pyplot.axes(projection='3d')
        ax.plot(waypoints[0], waypoints[1], waypoints[2], 'gray')

        ax.scatter(center_point[0], center_point[1], center_point[2], c='r')

        pyplot.show()

        return transpose(waypoints)


# 圆周运动
class CirclePlan:
    def __init__(self, accuracy):
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    def plan(self, center_point, rad, n):
        n = int(ceil(n / 2))
        x, y, z = circular_interpolat(center_point, rad, n)
        circle_point_set = [x.tolist(), y.tolist(), z.tolist()]
        circle_point_set = transpose(array(circle_point_set))

        circle_point_set = array(circle_point_set)
        # 最后回到圆心
        # circle_point_set = append(circle_point_set, array([center_point]), axis=0)
        return circle_point_set.astype(self.type)

    def test(self, center_point, rad, n):
        waypoints = self.plan(center_point, rad, n)

        waypoints = transpose(waypoints)

        ax = pyplot.axes(projection='3d')
        ax.plot(waypoints[0], waypoints[1], waypoints[2], 'gray')

        ax.scatter(center_point[0], center_point[1], center_point[2], c='r')

        pyplot.show()

        return transpose(waypoints)


# 水平直线运动
class LevelStraightPlan:
    def __init__(self, accuracy):
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    def plan(self, start_point, axis, n, interval):
        # 生成局部左右直线运动
        if axis == 'x':
            x_list = list()
            x, y, z = start_point
            temp = [x + i * interval for i in range(n+1)]
            temp = temp + temp[::-1][1:]
            # temp = temp + temp[::-1]
            x_list.extend(temp)

            temp = [x - i * interval for i in range(n+1)]
            temp = temp + temp[::-1][1:]
            # temp = temp + temp[::-1]
            x_list.extend(temp[1:])

            y_list = [y for _ in range(len(x_list))]
            z_list = [z for _ in range(len(x_list))]
            straight_point_set = transpose(array([x_list, y_list, z_list]))
            straight_point_set = array(straight_point_set)
            return straight_point_set.astype(self.type)

        elif axis == 'y':
            y_list = list()
            x, y, z = start_point
            temp = [y + i * interval for i in range(n+1)]
            temp = temp + temp[::-1][1:]
            # temp = temp + temp[::-1]
            y_list.extend(temp)

            temp = [y - i * interval for i in range(n+1)]
            temp = temp + temp[::-1][1:]
            # temp = temp + temp[::-1]
            y_list.extend(temp[1:])

            x_list = [x for _ in range(len(y_list))]
            z_list = [z for _ in range(len(y_list))]
            straight_point_set = transpose(array([x_list, y_list, z_list]))
            straight_point_set = array(straight_point_set)
            return straight_point_set.astype(self.type)

        elif axis == 'z':
            z_list = list()
            x, y, z = start_point
            temp = [z + i * interval for i in range(n+1)]
            temp = temp + temp[::-1][1:]
            # temp = temp + temp[::-1]
            z_list.extend(temp)

            temp = [z - i * interval for i in range(n+1)]
            temp = temp + temp[::-1][1:]
            # temp = temp + temp[::-1]
            z_list.extend(temp[1:])

            x_list = [x for _ in range(len(z_list))]
            y_list = [y for _ in range(len(z_list))]
            straight_point_set = transpose(array([x_list, y_list, z_list]))
            straight_point_set = array(straight_point_set)
            return straight_point_set.astype(self.type)

        else:
            return None

    def test(self, start_point, axis, n, interval):
        waypoints = self.plan(start_point, axis, n, interval)

        waypoints = transpose(waypoints)

        ax = pyplot.axes(projection='3d')
        ax.plot(waypoints[0], waypoints[1], waypoints[2], 'gray')

        ax.scatter(start_point[0], start_point[1], start_point[2], c='r')

        pyplot.show()

        return transpose(waypoints)


# 运动合成器
class Synthesizer:
    def __init__(self, accuracy):
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    @staticmethod
    def compose(waypoints, compose_point):
        waypoints = array(waypoints)
        compose_point = array(compose_point)

        waypoints_length, waypoints_dimension = waypoints.shape
        compose_point_length, compose_point_dimension = compose_point.shape

        if waypoints_dimension != compose_point_dimension:
            print("输入数据维度不匹配")
            return None

        if waypoints_length == compose_point_length:
            waypoints = waypoints + compose_point
        else:
            if waypoints_length >= compose_point_length:
                factor = waypoints_length // compose_point_length
                mod = waypoints_length % compose_point_length
                compose_point = concatenate([compose_point for _ in range(factor)], axis=0)
                compose_point = concatenate([compose_point, compose_point[:mod, :]], axis=0)

                waypoints = waypoints + compose_point
            else:
                waypoints = waypoints + compose_point[:waypoints_length, :]

        return waypoints

    def test(self, waypoints, compose_point):
        waypoints = self.compose(waypoints, compose_point)
        waypoints = transpose(waypoints)

        ax = pyplot.axes(projection='3d')

        ax.plot(waypoints[0], waypoints[1], waypoints[2], 'gray')

        pyplot.show()

        waypoints = transpose(waypoints)
        return waypoints.astype(self.type)


# 姿态轨迹规划
class GesturePlan:
    def __init__(self, accuracy):
        if accuracy == "float32":
            self.type = float32
        elif accuracy == "float64":
            self.type = float64
        else:
            self.type = float64

    def lerp_plan(self, euler_start, euler_end, n):
        # 创建四元数1
        q1 = Quaternion()
        q1.from_euler(*euler_start)
        # 创建四元数2
        q2 = Quaternion()
        q2.from_euler(*euler_end)

        # 线性姿态插补
        n_segment = n - 1  # 总姿态插补轨迹点是99+1==100
        q_list = interpolation_lerp(q1, q2, n_segment)
        # 变成来回两个过程
        # q_list = q_list + q_list[::-1]
        q_list = q_list + q_list[::-1][1:]
        # q_list = q_list + [q_list[-1] for _ in range(10)] + q_list[::-1][1:]
        euler_angle = list()
        # 转回欧拉角
        for q in q_list:
            rmat = to_rmat(q)
            roll, pitch, yaw = set_rotation_matrix(rmat)
            euler_angle.append([roll, pitch, yaw])

        euler_angle = array(euler_angle)
        return euler_angle.astype(self.type)

    def nlerp_plan(self, euler_start, euler_end, n):
        # 创建四元数1
        q1 = Quaternion()
        q1.from_euler(*euler_start)
        # 创建四元数2
        q2 = Quaternion()
        q2.from_euler(*euler_end)

        # 正规线性姿态插补
        n_segment = n - 1  # 总姿态插补轨迹点是99+1==100
        q_list = interpolation_nlerp(q1, q2, n_segment)
        # 变成来回两个过程
        # q_list = q_list + q_list[::-1]
        q_list = q_list + q_list[::-1][1:]
        # q_list = q_list + [q_list[-1] for _ in range(10)] + q_list[::-1][1:]

        euler_angle = list()
        # 转回欧拉角
        for q in q_list:
            rmat = to_rmat(q)
            roll, pitch, yaw = set_rotation_matrix(rmat)
            euler_angle.append([roll, pitch, yaw])

        euler_angle = array(euler_angle)
        return euler_angle.astype(self.type)

    def slerp_plan(self, euler_start, euler_end, n):
        # 创建四元数1
        q1 = Quaternion()
        q1.from_euler(*euler_start)
        # 创建四元数2
        q2 = Quaternion()
        q2.from_euler(*euler_end)

        # 球面线性姿态插补
        n_segment = n - 1  # 总姿态插补轨迹点是99+1==100
        q_list = interpolation_slerp(q1, q2, n_segment)
        # 变成来回两个过程
        # q_list = q_list + q_list[::-1]
        q_list = q_list + q_list[::-1][1:]
        # q_list = q_list + [q_list[-1] for _ in range(10)] + q_list[::-1][1:]

        euler_angle = list()
        # 转回欧拉角
        for q in q_list:
            rmat = to_rmat(q)
            roll, pitch, yaw = set_rotation_matrix(rmat)
            euler_angle.append([roll, pitch, yaw])

        euler_angle = array(euler_angle)
        return euler_angle.astype(self.type)

    def cone_plan(self, n, radius, base=None):
        euler_angle = interpolation_cone(n, radius, base)
        euler_angle = array(euler_angle)
        return euler_angle.astype(self.type)
