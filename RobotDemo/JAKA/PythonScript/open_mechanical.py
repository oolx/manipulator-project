"""
打开机器
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc


def start():
    ret = robot.power_on()  # 上电
    if ret[0] == 0:
        print("机械臂上电成功！")
    else:
        print("机械臂上电失败！")
        return False

    ret = robot.enable_robot()
    if ret[0] == 0:
        print("机械臂使能成功！")
    else:
        print("机械臂使能失败！")
        return False

    return True


if __name__ == "__main__":
    robot = jkrc.RC("192.168.31.77")  # 返回一个机器人对象
    robot.login()  # 登录

    # 开启debug
    robot.set_debug_mode(True)

    status = start()
    if status:
        print("机械臂已成功开启！")
    else:
        print("机械臂开启失败！")
    robot.logout()  # 登出
