"""
圆周运动轨迹规划
"""
from core.trajectory import CirclePlan

if __name__ == "__main__":
    # 圆周运动
    CirclePlan = CirclePlan(accuracy="float64")

    # 起始点
    start_point = [0, 0, 0]

    # 可视化
    points = CirclePlan.test(start_point, rad=50, n=50)

    print(len(points))
    # 50

