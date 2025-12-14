"""
姿态插补
"""
from core.trajectory import GesturePlan
from matplotlib import pyplot


def draw_normals():
    """
    画出法向量
    @return:
    """
    ax = pyplot.axes(projection='3d')
    # 绘制坐标轴
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')

    for normal in normals:
        ax.plot([0, normal[0]], [0, normal[1]], [0, normal[2]], '-k')
    pyplot.show()


if __name__ == "__main__":
    # 摇动左边姿态极值点
    left_euler = [3.0851312522877765, -0.12203342129944353, -0.938446085504831]
    # 垂直时姿态
    mid_euler = [3.1352815973701618, -0.0466863852519113, -0.9379060705323325]
    # 摇动右边姿态极值点
    right_euler = [-3.096091919990301, 0.017941984710501707, -0.9437693397234137]

    GesturePlan = GesturePlan(accuracy='float64')

    # 球形生成姿态插值轨迹
    posepoints = GesturePlan.slerp_plan(left_euler, right_euler, 50)

    # 圆锥旋转运动
    # posepoints = GesturePlan.cone_plan(50, 0.1, mid_euler)
    # 欧拉角变回法向量
    from core.Utilities.transform import Transform

    normals = Transform.eular2normal(posepoints)

    draw_normals()
