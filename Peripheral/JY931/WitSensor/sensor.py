import serial
from serial.tools import list_ports
from threading import Thread


# 获取串口设备对应的端口
def print_serial_port():
    ports = list(serial.tools.list_ports.comports())
    for port in ports:
        print(ports.index(port), port)


class JY931:
    def __init__(self):
        self.acc_data = [0.0] * 3
        self.w_data = [0.0] * 3
        self.angle_data = [0.0] * 3

        self.hex_data = None

        self.read_flag = False

    def connect(self, port, baud_rate, timeout=0.5):
        """
        连接
        :param port: 串口号
        :param baud_rate: 波特率
        :param timeout:
        :return:
        """
        self.link = serial.Serial(port, baud_rate, timeout=timeout)

    def set_zero_position(self):
        """
        设置零位
        :return:
        """
        pass

    def acc_adjust(self):
        """
        加速度计校准
        :return:
        """
        pass

    def read(self, length=33, debug=False):
        self.read_flag = True

        FrameState = 0
        Bytenum = 0
        CheckSum = 0  # 求和校验位

        acc_hex_data = [0.0] * 8
        gyro_hex_data = [0.0] * 8
        angle_hex_data = [0.0] * 8
        quat_hex_data = [0.0] * 8

        while True:
            self.hex_data = self.link.read(length)

            for data in self.hex_data:  # 在输入的数据进行遍历

                if FrameState == 0:  # 当未确定状态的时候，进入以下判断
                    if data == 0x55 and Bytenum == 0:  # 0x55位于第一位时候，开始读取数据，增大bytenum
                        CheckSum = data
                        Bytenum = 1
                        continue
                    elif data == 0x51 and Bytenum == 1:  # 在byte不为0 且 识别到 0x51 的时候，改变frame
                        CheckSum += data
                        FrameState = 1
                        Bytenum = 2
                    elif data == 0x52 and Bytenum == 1:  # 同理
                        CheckSum += data
                        FrameState = 2
                        Bytenum = 2
                    elif data == 0x53 and Bytenum == 1:
                        CheckSum += data
                        FrameState = 3
                        Bytenum = 2

                elif FrameState == 1:  # acc    #已确定数据代表加速度
                    if Bytenum < 10:  # 读取8个数据
                        acc_hex_data[Bytenum - 2] = data  # 从0开始
                        CheckSum += data
                        Bytenum += 1
                    else:
                        if data == (CheckSum & 0xff):  # 假如校验位正确
                            """
                            从hex数据中提取acc
                            """
                            axl = int(acc_hex_data[0])
                            axh = int(acc_hex_data[1])
                            ayl = int(acc_hex_data[2])
                            ayh = int(acc_hex_data[3])
                            azl = int(acc_hex_data[4])
                            azh = int(acc_hex_data[5])

                            k_acc = 16.0

                            acc_x = (axh << 8 | axl) / 32768.0 * k_acc
                            acc_y = (ayh << 8 | ayl) / 32768.0 * k_acc
                            acc_z = (azh << 8 | azl) / 32768.0 * k_acc
                            if acc_x >= k_acc:
                                acc_x -= 2 * k_acc
                            if acc_y >= k_acc:
                                acc_y -= 2 * k_acc
                            if acc_z >= k_acc:
                                acc_z -= 2 * k_acc

                            self.acc_data = [acc_x, acc_y, acc_z]

                        CheckSum = 0  # 各数据归零，进行新的循环判断
                        Bytenum = 0
                        FrameState = 0

                elif FrameState == 2:  # gyro

                    if Bytenum < 10:
                        gyro_hex_data[Bytenum - 2] = data
                        CheckSum += data
                        Bytenum += 1
                    else:
                        if data == (CheckSum & 0xff):
                            """
                            从hex数据中提取角速度w
                            """
                            wxl = int(gyro_hex_data[0])
                            wxh = int(gyro_hex_data[1])
                            wyl = int(gyro_hex_data[2])
                            wyh = int(gyro_hex_data[3])
                            wzl = int(gyro_hex_data[4])
                            wzh = int(gyro_hex_data[5])
                            k_gyro = 2000.0

                            gyro_x = (wxh << 8 | wxl) / 32768.0 * k_gyro
                            gyro_y = (wyh << 8 | wyl) / 32768.0 * k_gyro
                            gyro_z = (wzh << 8 | wzl) / 32768.0 * k_gyro
                            if gyro_x >= k_gyro:
                                gyro_x -= 2 * k_gyro
                            if gyro_y >= k_gyro:
                                gyro_y -= 2 * k_gyro
                            if gyro_z >= k_gyro:
                                gyro_z -= 2 * k_gyro

                            self.w_data = [gyro_x, gyro_y, gyro_z]

                        CheckSum = 0
                        Bytenum = 0
                        FrameState = 0

                elif FrameState == 3:  # angle
                    if Bytenum < 10:
                        angle_hex_data[Bytenum - 2] = data
                        CheckSum += data
                        Bytenum += 1
                    else:
                        if data == (CheckSum & 0xff):
                            """
                            从hex数据中提取角度
                            """
                            rxl = int(angle_hex_data[0])
                            rxh = int(angle_hex_data[1])
                            ryl = int(angle_hex_data[2])
                            ryh = int(angle_hex_data[3])
                            rzl = int(angle_hex_data[4])
                            rzh = int(angle_hex_data[5])
                            k_angle = 180.0

                            angle_x = (rxh << 8 | rxl) / 32768.0 * k_angle
                            angle_y = (ryh << 8 | ryl) / 32768.0 * k_angle
                            angle_z = (rzh << 8 | rzl) / 32768.0 * k_angle
                            if angle_x >= k_angle:
                                angle_x -= 2 * k_angle
                            if angle_y >= k_angle:
                                angle_y -= 2 * k_angle
                            if angle_z >= k_angle:
                                angle_z -= 2 * k_angle

                            self.angle_data = [angle_x, angle_y, angle_z]

                        CheckSum = 0
                        Bytenum = 0
                        FrameState = 0

                if debug is True:
                    print("a(g):%10.3f\t%10.3f\t%10.3f" % tuple(self.acc_data))
                    print("w(deg/s):%10.3f\t%10.3f\t%10.3f" % tuple(self.w_data))
                    print("Angle(deg):%10.3f\t%10.3f\t%10.3f" % tuple(self.angle_data))

    def start_read_stream(self, debug=False):
        self.read_thread = Thread(target=lambda: self.read(debug=debug))
        self.read_thread.setDaemon(True)
        self.read_thread.start()

    def read_acc_data(self):
        if self.read_flag:
            return self.acc_data
        else:
            print("请先开启读取数据流")

    def read_gyro_data(self):
        if self.read_flag:
            return self.w_data
        else:
            print("请先开启读取数据流")

    def read_angle_data(self):
        if self.read_flag:
            return self.angle_data
        else:
            print("请先开启读取数据流")
