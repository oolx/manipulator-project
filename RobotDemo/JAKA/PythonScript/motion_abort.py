"""
停止运动
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc
from time import sleep

if __name__ == "__main__":

    robot = jkrc.RC("192.168.31.77")  # 返回一个机器人对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    ret = robot.motion_abort()

    if ret[0] == 0:
        print("停止运动成功！！！")

    sleep(5)
    robot.logout()  # 登出
