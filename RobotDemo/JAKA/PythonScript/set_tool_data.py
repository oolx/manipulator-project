"""
设置指定ID号工具坐标系信息
"""

import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":

    robot = jkrc.RC("192.168.31.77")  # 返回一个机器人对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    # 参数
    tool_id = 1

    tcp = [0, 0, 20, 0, 0, 0]
    name = "MassageTools"
    ret = robot.set_tool_data(tool_id, tcp, name)

    if ret[0] == 0:
        print("设置No.{}工具信息成功".format(tool_id))

    robot.logout()  # 登出
