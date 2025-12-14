"""
获取末端TCP位姿
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":

    robot = jkrc.RC("192.168.31.77")  # 返回一个机器人对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    ret = robot.get_tcp_position()

    if ret[0] == 0:
        print("{},{},{},{},{},{}".format(ret[1][0], ret[1][1], ret[1][2], ret[1][3], ret[1][4],
                                         ret[1][5]))

    robot.logout()  # 登出
