import sys
from time import sleep
from datetime import datetime

sys.path.append(r'jakaAPI_2.1.2/windows/python/lib64')

import jkrc


class JAKARobot:
    def __init__(self, ip="10.5.5.100"):
        self.robot = jkrc.RC(ip)  # 返回一个机器人对象
        self.robot.login()  # 登录

        # 力控状态，True为开启，False为关闭
        self.force_control_status = False

        # 力控数据
        self.force_time_data = dict()
        self.force_time_data['time'] = []
        self.force_time_data['value'] = []

        # 六维力, 每个维度都可以设置是否启用，阻尼力，恒力，法相追踪，回弹力
        self.force = {0: [0, 0, 0, 0, 0], 1: [0, 0, 0, 0, 0], 2: [0, 0, 0, 0, 0], 3: [0, 0, 0, 0, 0], 4: [0, 0, 0, 0, 0], 5: [0, 0, 0, 0, 0]}

    def is_in_pos(self):
        """
        获取机器人运动状态
        @return:
        """
        ret = self.robot.is_in_pos()
        if ret[0] == 0:
            return ret[1]
        else:
            return 0

    def get_robot_status(self):
        """
        获取机器人状态
        :return:
        """
        ret = self.robot.get_robot_status()

        # if ret[0] != 0:
        #     pass

        status_data = ret[1]

        data = dict()
        data.setdefault("运行出错标志", status_data[0])
        data.setdefault("运动到位标志", status_data[1])
        data.setdefault("上电标志", status_data[2])
        data.setdefault("使能标志", status_data[3])
        data.setdefault("运行倍率", status_data[4])
        data.setdefault("检测碰撞标志", status_data[5])
        data.setdefault("拖拽状态标志", status_data[6])
        data.setdefault("处于限位标志", status_data[7])
        data.setdefault("目前使用的用户坐标系 id", status_data[8])
        data.setdefault("目前使用的工具坐标系 id", status_data[9])
        data.setdefault("控制柜数字输出信号", status_data[10])
        data.setdefault("控制柜数字输入信号", status_data[11])
        data.setdefault("控制柜模拟输出信号", status_data[12])
        data.setdefault("控制柜模拟输入信号", status_data[13])
        data.setdefault("末端工具数字输出信号", status_data[14])
        data.setdefault("末端工具数字输入信号", status_data[15])
        data.setdefault("末端工具模拟输入信号", status_data[16])
        data.setdefault("外部扩展模块 IO 信号", status_data[17])
        data.setdefault("末端的笛卡尔空间位置值", status_data[18])
        data.setdefault("关节空间位置", status_data[19])
        data.setdefault("状态监测数据", status_data[20])
        data.setdefault("力矩传感器状态监测数据", status_data[21])
        data.setdefault("sdk与控制器连接通道是否正常", status_data[22])
        data.setdefault("急停标志", status_data[23])

        return data

    def get_tcp_position(self):
        """
        获取机器人末端位置
        """
        ret = self.robot.get_tcp_position()
        if ret[0] == 0:
            return ret[1]
        else:
            return None

    def open_mechanical(self):
        """
        开启机器人
        :return:
        """

        def start():
            ret = self.robot.power_on()  # 上电
            if ret[0] == 0:
                print("机械臂上电成功！")
            else:
                print("机械臂上电失败！")
                return False

            ret = self.robot.enable_robot()
            if ret[0] == 0:
                print("机械臂使能成功！")
            else:
                print("机械臂使能失败！")
                return False

            return True

        # 开启debug
        # self.robot.set_debug_mode(True)
        self.robot.login()  # 登录
        status = start()
        if status:
            print("机械臂已成功开启！")
        else:
            print("机械臂开启失败！")

    def close_mechanical(self):
        """
        关闭机器人
        :return:
        """

        def stop():
            ret = self.robot.disable_robot()
            if ret[0] == 0:
                print("机械臂下使能成功！")
            else:
                print("机械臂下使能失败！")
                return False

            ret = self.robot.power_off()  # 上电
            if ret[0] == 0:
                print("机械臂掉电成功！")
            else:
                print("机械臂掉电失败！")
                return False

            return True

        # 开启debug
        # robot.set_debug_mode(True)
        status = stop()
        if status:
            print("机械臂已成功关闭！")
        else:
            print("机械臂关闭失败！")
        self.robot.logout()  # 登出

    def move(self, end_pos, move_mode, is_block, speed, acc, tol):
        """
        机器人机械臂移动
        :param end_pos:
        :param move_mode:
        :param is_block:
        :param speed:
        :param acc:
        :param tol:
        :return:
        """
        ret = self.robot.linear_move_extend(end_pos, move_mode, is_block, speed, acc, tol)
        # if ret[0] != 0:
        #     pass
        return ret

    def pause(self):
        """
        暂停机器人运动
        :return:
        """
        ret = self.robot.program_pause()

        if ret[0] == 0:
            print("暂停运动成功！！！")

        return ret

    def resume(self):
        """
        恢复机器人运动
        :return:
        """
        ret = self.robot.program_resume()

        if ret[0] == 0:
            print("恢复运动成功！！！")

        return ret

    def abort(self):
        """
        终止机器人运动
        :return:
        """
        ret = self.robot.program_abort()

        if ret[0] == 0:
            print("停止运动成功！！！")

        # # 抬起机械臂
        # ret = self.robot.get_tcp_position()
        # if ret[0] == 0:
        #     _x, _y, _z, _rx, _ry, _rz = ret[1]
        #     ret = self.robot.linear_move_extend([_x, _y, _z + 200, _rx, _ry, _rz], 0, True, speed=50, acc=10, tol=100)
        #     if ret[0] == 0:
        #         print("抬起机械臂运动成功！！！")

        # 如果力控正在打开，则关闭
        ret = self.robot.enable_admittance_ctrl(0)
        if ret[0] == 0:
            print("关闭力控成功！！！")

    def init_force_control(self, axis, ftUser, ftConstan, ftNormalTrac, ftReboundFK):
        """
        初始化和开启力控
        @param axis:
        @param ftUser:
        @param ftConstan:
        @param ftNormalTrac:
        @param ftReboundFK:
        @return:
        """
        sensor_brand = 6
        # 保存设置参数
        self.force[axis] = [1, ftUser, ftConstan, ftNormalTrac, ftReboundFK]

        # 1 为 SONY 索尼半导体；2 为 BoschSensortec 博世；3 为 ST 意法半导体
        self.robot.set_torsenosr_brand(sensor_brand)

        # 开启力矩传感器
        self.robot.set_torque_sensor_mode(1)

        # 设置力控类型和传感器初始化状态
        self.robot.set_compliant_type(1, 1)

        # 设置柔顺控制参数
        self.robot.set_admit_ctrl_config(axis, axis + 1, ftUser, ftConstan, ftNormalTrac, ftReboundFK)

        # 延时一段时间等力控初始化稳定
        sleep(2)

        # 设置力控拖拽使能，1打开，0关闭
        ret = self.robot.enable_admittance_ctrl(1)
        if ret[0] == 0:
            print("力控导纳控制已成功使能！")
            self.force_control_status = True
        else:
            print("力控导纳控制使能失败！")
            self.force_control_status = False

        # 延时一段时间等力控初始化稳定
        sleep(3)

    def close_force_control(self):
        """
        关闭力控
        :return:
        """
        if self.force_control_status:
            ret = self.robot.enable_admittance_ctrl(0)
            if ret[0] == 0:
                print("力控导纳控制已成功关闭使能！")
                self.force_control_status = False
            else:
                print("力控导纳控制关闭使能失败！")
        else:
            print("力控导纳控制未使能，所以它不能被关闭！")

    def giving_force(self, axis, applied_force, n, duration):
        """
        施加恒力 ftConstan
        @param axis:
        @param applied_force:
        @param n:
        @param duration:
        @return:
        """
        opt, ftUser, ftConstan, ftNormalTrac, ftReboundFK = self.force[axis]

        self.robot.set_admit_ctrl_config(axis, axis + 1, ftUser, ftConstan, 0, 0)

        for i in range(1, n + 1):
            self.robot.set_admit_ctrl_config(axis, axis + 1, ftUser, ftConstan + i * (applied_force - ftConstan) / n, 0, 0)
            sleep(duration / n)

        # 保存设置参数
        self.force[axis] = [1, ftUser, applied_force, 0, 0]

    def revoke_force(self, axis, applied_force, n, duration):
        """
        撤销恒力 ftConstan
        @param axis:
        @param applied_force:
        @param n:
        @param duration:
        @return:
        """

        opt, ftUser, ftConstan, ftNormalTrac, ftReboundFK = self.force[axis]

        for i in range(1, n + 1):
            self.robot.set_admit_ctrl_config(axis, axis + 1, ftUser, ftConstan + i * (applied_force - ftConstan) / n, 0, 0)
            sleep(duration / n)

        self.robot.set_admit_ctrl_config(axis, axis + 1, ftUser, applied_force, 0, 0)

        # 保存设置参数
        self.force[axis] = [1, ftUser, applied_force, 0, 0]

        sleep(1)

    def timing_update_force_data(self, second):
        print("机器人正在定时获取力数据")
        self.force_time_data['time'] = []
        self.force_time_data['value'] = []
        while True:
            if self.force_control_status:
                data = self.get_robot_status()
                """
                记录力控Z轴数据
                6 个力矩传感器实际接触力值:(-0.9000000000000005, 2.0000000000000004, -9.100000000000007, -0.4999999999999998, -0.20000000000000037, 0.0)
                """
                self.force_time_data['time'].append(datetime.now().strftime("%H:%M:%S"))
                self.force_time_data['value'].append(data['力矩传感器状态监测数据'][5][2])

                # if len(self.force_time_data['time']) > 5:
                #     self.force_time_data['time'].pop(0)
                #     self.force_time_data['value'].pop(0)

                sleep(second)
            else:
                break