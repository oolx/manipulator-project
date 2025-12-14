"""
简单线性规划
"""
from core.trajectory import SimpleLinearPlan

if __name__ == "__main__":
    # 简单线性规划
    SimpleLinearPlan = SimpleLinearPlan(accuracy="float64")

    # 两点
    point_start = [459.4772526641669, 672.775573308288, 139.50116302644034]

    point_end = [294.17639558960553, 502.64258119751645, 245.0488885485108]

    # 可视化
    points = SimpleLinearPlan.test(point_start, point_end, n=10)
    # 11

    print(len(points))
