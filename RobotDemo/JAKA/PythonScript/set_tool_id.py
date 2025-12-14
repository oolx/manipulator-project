"""
设置当前使用的工作坐标系 ID
"""

import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":

    robot = jkrc.RC("192.168.31.77")  # 返回一个机器人对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    tool_id = 1
    ret = robot.set_tool_id(tool_id)

    if ret[0] == 0:
        print("设置当前使用的工具为{}成功".format(tool_id))

    robot.logout()  # 登出
