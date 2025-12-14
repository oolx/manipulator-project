"""
三次样条插补
"""
from core.trajectory import CubicSplinePlan

if __name__ == "__main__":
    # 多点间三次样条插补规划
    CubicSplinePlan = CubicSplinePlan(interval=0.1, accuracy="float64")

    # 多点
    point_set = [[600, 400, 500],
                 [459.4772526641669, 672.775573308288, 139.50116302644034],
                 [294.17639558960553, 502.64258119751645, 245.0488885485108],
                 [452.5594700869442, 490.15771617601763, 146.86244278241972],
                 [488.15427834177046, 624.4742180807357, 239.36379319156214]]

    t_list = [0, 2, 4, 6, 8]

    # 可视化
    points = CubicSplinePlan.test(point_set, t_list)

    print(len(points))
    # 80
