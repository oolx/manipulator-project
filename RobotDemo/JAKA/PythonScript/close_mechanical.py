"""
关闭机械臂
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc


def close():
    ret = robot.disable_robot()
    if ret[0] == 0:
        print("机械臂下使能成功！")
    else:
        print("机械臂下使能失败！")
        return False

    ret = robot.power_off()  # 上电
    if ret[0] == 0:
        print("机械臂掉电成功！")
    else:
        print("机械臂掉电失败！")
        return False

    return True


if __name__ == "__main__":
    robot = jkrc.RC("192.168.31.77")  # 返回一个机器人对象
    robot.login()  # 登录

    # 开启debug
    robot.set_debug_mode(True)

    status = close()
    if status:
        print("机械臂已成功关闭！")
    else:
        print("机械臂关闭失败！")
    robot.logout()  # 登出
