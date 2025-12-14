"""
螺旋运动
"""
from core.trajectory import HelicalPlan

if __name__ == "__main__":
    # 螺旋运动
    HelicalPlan = HelicalPlan(accuracy="float64")

    # 起始点
    start_point = [0, 0, 0]

    # 可视化
    points = HelicalPlan.test(start_point, n=100, bore=8, rad=0.1, d=0.1)
    print(len(points))
    # 100
