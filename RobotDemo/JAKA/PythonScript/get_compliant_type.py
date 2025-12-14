"""
获取柔顺控制方式
"""
import sys

sys.path.append('F:\\jakaAPI_2.1.2\\windows\\python\\lib64')

import jkrc

if __name__ == "__main__":

    robot = jkrc.RC("192.168.31.76")  # 返回一个机器人对象
    robot.login()  # 登录
    robot.power_on()  # 上电
    robot.enable_robot()

    ret = robot.get_compliant_type()
    sensor_compensation = ret[1]
    compliance_type = ret[2]

    if sensor_compensation:
        print("开启传感器补偿")
    else:
        print("未开启传感器补偿")

    if compliance_type == 0:
        print("不使用任何一种柔顺控制方法")
    elif compliance_type == 1:
        print("恒力柔顺控制")
    elif compliance_type == 2:
        print("速度柔顺控制")
    else:
        pass

    robot.logout()  # 登出
