"""
水平直线运动
"""
from core.trajectory import LevelStraightPlan

if __name__ == "__main__":
    # 水平直线运动
    LevelStraightPlan = LevelStraightPlan(accuracy="float64")

    # 起始点
    start_point = [0, 0, 0]

    # 可视化
    points = LevelStraightPlan.test(start_point, axis='y', n=2, interval=2)
    print(points)
    # 5
    # o<->o<->o
