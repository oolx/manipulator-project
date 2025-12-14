"""
设置当前使用的用户坐标系 ID
"""

import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":

    robot = jkrc.RC("192.168.31.77")  # 返回一个机器人对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    ret = robot.set_user_frame_id(2)

    if ret[0] == 0:
        print("切换用户坐标系成功")

    robot.logout()  # 登出
