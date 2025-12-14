"""
力控柔顺控制
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":
    robot = jkrc.RC("192.168.31.76")  # 返回一个机器人对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    # 1 为 SONY 索尼半导体；2 为 BoschSensortec 博世；3 为 ST 意法半导体
    robot.set_torsenosr_brand(6)

    # 开启力矩传感器
    robot.set_torque_sensor_mode(1)

    # 设置力控类型和传感器初始化状态
    robot.set_compliant_type(1, 1)
    print("inint sensor comple")
    print("ready to run")
    # 设置柔顺控制参数
    robot.set_admit_ctrl_config(0, 0, 10, 0, 0, 0)
    robot.set_admit_ctrl_config(1, 0, 10, 0, 0, 0)
    robot.set_admit_ctrl_config(2, 1, 5, 10, 0, 0)

    robot.set_admit_ctrl_config(3, 0, 10, 0, 0, 0)
    robot.set_admit_ctrl_config(4, 0, 10, 0, 0, 0)
    robot.set_admit_ctrl_config(5, 0, 10, 0, 0, 0)

    # 设置力控拖拽使能，1打开，0关闭
    robot.enable_admittance_ctrl(1)
    print("enable_admittance_ctrl open！")
    print("input any word to quit:")
    input()

    # robot.enable_admittance_ctrl(0)

    # 关闭力矩传感器
    # robot.set_torque_sensor_mode(0)

    robot.logout()  # 登出
