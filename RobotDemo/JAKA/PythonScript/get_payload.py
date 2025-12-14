"""
获取负载信息
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":

    robot = jkrc.RC("192.168.31.76")  # 返回一个机器人对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    ret = robot.get_payload()

    if ret[0] == 0:
        print("负载质量：{}，质心坐标：{}".format(ret[1][0], ret[1][1]))

    robot.logout()  # 登出
