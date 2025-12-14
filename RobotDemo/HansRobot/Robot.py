import sys
from time import sleep
from CPS import CPSClient


class ElfinRobot:
    def __init__(self, ip="192.168.0.10"):
        # 实例化
        self.robot = CPSClient()
        # 连接机器人服务器
        self.robot.HRIF_Connect(0, ip, 10003)  # 返回一个机器人对象

        # 正在运动状态
        self.is_in_pos_flag = False

        # 暂停状态，True为开启，False为关闭
        self.pause_flag = False

        # 退出运行状态，True为开启，False为关闭
        self.abort_flag = False

    def is_in_pos(self):
        """
        获取机器人运动状态
        @return:1 正在运行 0 运行完毕
        """
        status = list()

        self.robot.HRIF_ReadRobotFlags(0, 0, status)
        if len(status) > 0:
            return int(status[0])
        else:
            return 1

        # self.robot.HRIF_IsMotionDone(0, 0, status)
        #
        # if status[0] is False:
        #     return 1
        # else:
        #     return 0

    def wait_motion(self):
        # self.robot._wait_motion(0)
        while True:
            if self.is_in_pos() == 0:
                break
            continue

    def get_robot_status(self):
        """
        获取机器人状态
        :return:
        """
        status = list()
        self.robot.HRIF_ReadRobotState(0, 0, status)
        data = dict()
        data.setdefault("运动中状态", status[0])
        data.setdefault("已使能状态", status[1])
        data.setdefault("错误状态", status[2])
        data.setdefault("错误码", status[3])
        data.setdefault("错误轴 ID", status[4])
        data.setdefault("抱闸状态", status[5])
        data.setdefault("暂停状态", status[6])
        data.setdefault("急停状态", status[7])
        data.setdefault("安全光幕状态", status[8])
        data.setdefault("已上电状态", status[9])
        data.setdefault("电箱连接状态", status[10])
        data.setdefault("路点运动状态", status[11])
        data.setdefault("到位状态", status[12])
        return data

    def get_tcp_position(self):
        """
        获取机器人末端位置
        """
        # 定义返回值空列表
        result = list()
        # 读取当前实际位置信息
        self.robot.HRIF_ReadActPos(0, 0, result)
        """
        # 读取关节位置变量
        dJ1 = float(result[0])
        dJ2 = float(result[1])
        dJ3 = float(result[2])
        dJ4 = float(result[3])
        dJ5 = float(result[4])
        dJ6 = float(result[5])
        # 读取空间位置变量
        dX = float(result[6])
        dY = float(result[7])
        dZ = float(result[8])
        dRx = float(result[9])
        dRy = float(result[10])
        dRz = float(result[11])
        # 读取工具坐标变量
        dTcp_X = float(result[12])
        dTcp_Y = float(result[13])
        dTcp_Z = float(result[14])
        dTcp_Rx = float(result[15])
        dTcp_Ry = float(result[16])
        dTcp_Rz = float(result[17])
        # 读取用户坐标变量
        dUcs_X = float(result[18])
        dUcs_Y = float(result[19])
        dUcs_Z = float(result[20])
        dUcs_Rx = float(result[21])
        dUcs_Ry = float(result[22])
        dUcs_Rz = float(result[23])
        """
        return [float(result[6]), float(result[7]), float(result[8]), float(result[9]), float(result[10]), float(result[11])]

    def open_mechanical(self):
        """
        开启机器人
        :return:
        """
        while True:
            status = self.get_robot_status()
            if status['已上电状态'] == '1':
                break
            self.robot.HRIF_Electrify(0)  # 上电
            sleep(1)

        while True:
            status = self.get_robot_status()
            if status['已使能状态'] == '1':
                break
            self.robot.HRIF_GrpEnable(0, 0)  # 上使能
            sleep(1)

    def close_mechanical(self):
        """
        关闭机器人
        :return:
        """
        while True:
            status = self.get_robot_status()
            if status['已使能状态'] == '0':
                break
            self.robot.HRIF_GrpDisable(0, 0)  # 下使能
            sleep(1)

        while True:
            status = self.get_robot_status()
            if status['已上电状态'] == '0':
                break
            self.robot.HRIF_BlackOut(0)  # 掉电
            sleep(1)

    def set_speed_multiplier(self, multiplier=1):
        self.robot.HRIF_SetOverride(0, 0, multiplier)

    def long_move(self, pcsId, derection, state=1):
        self.robot.HRIF_LongJogL(0, 0, pcsId, derection, state)

    def long_move_event(self):
        self.robot.HRIF_LongMoveEvent(0, 0)

    def move(self, end_pos, move_mode, is_block, speed, acc, tol):
        """
        机器人机械臂移动
        @param end_pos:
        @param move_mode:
        @param is_block:
        @param speed:
        @param acc:
        @param tol:
        @return:
        """
        # 机器人直线运动到指定的空间坐标位置
        ret = self.robot.HRIF_MoveL(0, 0, end_pos, [0, 0, 0, 0, 0, 0], 'TCP', 'Plane_0205', speed, acc, tol, 0, 0, 0, 0)
        """
        *	@param boxID:电箱ID
        *	@param rbtID:机器人ID,一般为0
        *	@param points : 目标迪卡尔位置
        *	@param RawACSpoints : 目标关节位置
        *	@param tcp : 工具坐标名称
        *	@param ucs : 用户坐标名称
        *	@param speed : 运动速度,速度单位是毫米每秒,度每秒,加速度毫米每秒平方,度每秒平方
        *	@param Acc : 运动加速度,速度单位是毫米每秒,度每秒,加速度毫米每秒平方,度每秒平方
        *	@param radius : 是过渡半径,单位毫米
        *	@param isSeek,bit,state:探寻参数,当isSeek为1,则开启探寻,这时电箱的DO bit位为state时,就停止运动,否则运动到目标点再停止
        *	@param cmdID:当前路点ID,可以自定义,也可以按顺序设置为“1”,“2”,“3”
        """

        if is_block:
            self.wait_motion()

        return ret

    # def pause(self):
    #     """
    #     暂停机器人运动
    #     :return:
    #     """
    #     ret = self.robot.HRIF_GrpInterrupt(0, 0)
    #
    #     if ret == 0:
    #         print("暂停运动成功！！！")
    #
    #     return ret
    #
    # def resume(self):
    #     """
    #     恢复机器人运动
    #     :return:
    #     """
    #     ret = self.robot.HRIF_GrpContinue(0, 0)
    #
    #     if ret == 0:
    #         print("恢复运动成功！！！")
    #
    #     return ret

    # def abort(self):
    #     """
    #     终止机器人运动
    #     :return:
    #     """
    #     ret = self.robot.HRIF_GrpStop(0, 0)
    #
    #     if ret == 0:
    #         print("停止运动成功！！！")

    def pause(self):
        self.pause_flag = True
        print("暂停运动成功！！！")

    def resume(self):
        self.pause_flag = False
        print("恢复运动成功！！！")

    def abort(self):
        self.abort_flag = True
        print("停止运动成功！！！")
