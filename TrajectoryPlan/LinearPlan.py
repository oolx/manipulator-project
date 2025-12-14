"""
线性插补
"""
from core.trajectory import LinearPlan

if __name__ == "__main__":
    # 线性插补
    LinearPlan = LinearPlan(interval=0.1, accuracy="float64")

    # 多点（600, 400, 500）
    point_set = [[459.4772526641669, 672.775573308288, 139.50116302644034],
                 [294.17639558960553, 502.64258119751645, 245.0488885485108],
                 [452.5594700869442, 490.15771617601763, 146.86244278241972],
                 [488.15427834177046, 624.4742180807357, 239.36379319156214]]

    t_list = [0, 2, 4, 6]

    # 可视化
    points = LinearPlan.test(point_set, t_list)
    print(len(points))
    # 63
