"""
椭圆运动
"""
from core.trajectory import EllipsePlan

if __name__ == "__main__":
    EllipsePlan = EllipsePlan(accuracy="float64")

    # 起始点
    start_point = [0, 0, 0]

    # 可视化
    points = EllipsePlan.test(start_point, a=100, b=50, n=50)
    print(len(points))
    # 50
