"""
多点三次样条+螺旋
"""
"""
from core.trajectory import CubicSplinePlan
from core.trajectory import HelicalPlan
from core.trajectory import Synthesizer

if __name__ == "__main__":
    # 多点间三次样条插补规划
    CubicSplinePlan = CubicSplinePlan(interval=0.01, accuracy="float64")

    # 多点
    point_set = [[459.4772526641669, 672.775573308288, 139.50116302644034],
                 [294.17639558960553, 502.64258119751645, 245.0488885485108],
                 [452.5594700869442, 490.15771617601763, 146.86244278241972],
                 [488.15427834177046, 624.4742180807357, 239.36379319156214]]

    t_list = [0, 2, 4, 6]

    cubicspline_points = CubicSplinePlan.plan(point_set, t_list)

    # 螺旋运动
    HelicalPlan = HelicalPlan(accuracy="float64")

    # 起始点
    start_point = [0, 0, 0]

    helical_points = HelicalPlan.plan(start_point, n=20, bore=8, rad=0.1, d=0.1)

    # 合成
    Synthesizer = Synthesizer(accuracy="float64")
    total_points = Synthesizer.test(cubicspline_points, helical_points)

    print(len(total_points))
    # 600
"""

"""
多点线性直线+圆周
"""
"""
from core.trajectory import LinearPlan
from core.trajectory import CirclePlan
from core.trajectory import Synthesizer

if __name__ == "__main__":
    # 线性插补
    LinearPlan = LinearPlan(interval=0.01, accuracy="float64")

    # 多点
    point_set = [[459.4772526641669, 672.775573308288, 139.50116302644034],
                 [294.17639558960553, 502.64258119751645, 245.0488885485108],
                 [452.5594700869442, 490.15771617601763, 146.86244278241972],
                 [488.15427834177046, 624.4742180807357, 239.36379319156214]]

    t_list = [0, 2, 4, 6]

    linear_points = LinearPlan.test(point_set, t_list)

    # 圆周运动
    CirclePlan = CirclePlan(accuracy="float64")

    # 起始点
    start_point = [0, 0, 0]

    circle_points = CirclePlan.test(start_point, rad=10, n=20)

    # 合成
    Synthesizer = Synthesizer(accuracy="float64")
    total_points = Synthesizer.test(linear_points, circle_points)

    print(len(total_points))
    # 603
"""
