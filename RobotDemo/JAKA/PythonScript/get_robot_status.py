"""
获取机器人信息
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":
    robot = jkrc.RC("192.168.31.77")  # 返回一个对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    ret = robot.get_robot_status()

    # if ret[0] == 0:
    #     print(ret[1])

    status_data = ret[1]

    data = dict()
    data.setdefault("运行出错标志", status_data[0])
    data.setdefault("运动到位标志", status_data[1])
    data.setdefault("上电标志", status_data[2])
    data.setdefault("使能标志", status_data[3])
    data.setdefault("运行倍率", status_data[4])
    data.setdefault("检测碰撞标志", status_data[5])
    data.setdefault("拖拽状态标志", status_data[6])
    data.setdefault("处于限位标志", status_data[7])
    data.setdefault("目前使用的用户坐标系 id", status_data[8])
    data.setdefault("目前使用的工具坐标系 id", status_data[9])
    data.setdefault("控制柜数字输出信号", status_data[10])
    data.setdefault("控制柜数字输入信号", status_data[11])
    data.setdefault("控制柜模拟输出信号", status_data[12])
    data.setdefault("控制柜模拟输入信号", status_data[13])
    data.setdefault("末端工具数字输出信号", status_data[14])
    data.setdefault("末端工具数字输入信号", status_data[15])
    data.setdefault("末端工具模拟输入信号", status_data[16])
    data.setdefault("外部扩展模块 IO 信号", status_data[17])
    data.setdefault("末端的笛卡尔空间位置值", status_data[18])
    data.setdefault("关节空间位置", status_data[19])
    data.setdefault("状态监测数据", status_data[20])
    data.setdefault("力矩传感器状态监测数据", status_data[21])
    data.setdefault("sdk与控制器连接通道是否正常", status_data[22])
    data.setdefault("急停标志", status_data[23])

    print(data['力矩传感器状态监测数据'])

    """
    力矩传感器 ip
    力矩传感器端口号
    工具负载（负载质量、质心 x 轴坐标、质心 y 轴坐标、质心 z 轴坐标）
    力矩传感器状态
    力矩传感器异常错误码
    6 个力矩传感器实际接触力值
    6 个力矩传感器原始读数值
    (0, 0, (0.0, 0.0, 0.0, 0.0), 1, 0, (-0.6999999999999997, 1.1, -10.599999999999993, -0.40000000000000013, 0.0, 0.0), (2.6, 14.6, -115.3, -2.2, 3.1, 0.2))
    """

    print("6 个力矩传感器实际接触力值:{}".format(data['力矩传感器状态监测数据'][5]))
    """
    6 个力矩传感器实际接触力值:(-0.9000000000000005, 2.0000000000000004, -9.100000000000007, -0.4999999999999998, -0.20000000000000037, 0.0)
    """
    """
    没力时：
    6 个力矩传感器实际接触力值:(0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
    """

    print("6 个力矩传感器原始读数值:{}".format(data['力矩传感器状态监测数据'][6]))
    """
    6 个力矩传感器原始读数值:(2.3, 15.3, -113.7, -2.3, 2.9, 0.2)
    """
    """
    没力时：
    6 个力矩传感器原始读数值:(3.2, 13.3, -104.7, -1.8, 3.1, 0.2)
    """

    robot.logout()  # 登出
