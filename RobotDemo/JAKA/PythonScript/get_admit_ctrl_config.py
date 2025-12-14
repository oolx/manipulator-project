"""
获取柔顺控制配置
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":

    robot = jkrc.RC("192.168.31.76")  # 返回一个机器人对象
    robot.login()  # 登录
    # robot.power_on()  # 上电
    # robot.enable_robot()

    ret = robot.get_admit_ctrl_config()

    print(ret)

    robot.logout()  # 登出
