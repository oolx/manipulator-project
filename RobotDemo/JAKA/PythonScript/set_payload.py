"""
设置负载
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":

    robot = jkrc.RC("192.168.31.76")  # 返回一个机器人对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    ret = robot.set_payload(mass=1, centroid=[0.01, 0.02, 0.03])

    if ret[0] == 0:
        print("设置机器人负载成功")

    robot.logout()  # 登出
