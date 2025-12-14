# from core.CameraDemo.RealSense import RealSenseD453i
from core.CameraDemo.Orbbec import AstraPro
from core.RobotDemo.Robot import JAKARobot
from threading import Thread
from pickle import dump
import cv2
import os


def display():
    global color_image
    while True:
        if cv2.waitKey(1) == 27:
            break
        # color_image = Camer.read_color_img()
        color_image = Camer.read_uvc_img()

        retval, corners = cv2.findChessboardCorners(color_image, (8, 11))
        images = color_image.copy()
        cv2.drawChessboardCorners(images, (11, 8), corners, retval)

        # 显示图片
        # 将窗口设置为始终置于顶层
        cv2.imshow('RealSense', images)
        cv2.setWindowProperty("RealSense", cv2.WND_PROP_TOPMOST, 1)

    # 释放内存
    cv2.destroyAllWindows()


color_image = None

if __name__ == "__main__":
    # 初始化相机
    Camer = AstraPro()
    # Camer.init_stream(enable_color=True)
    # Camer.start_stream()
    Camer.start_uvc_stream(capture_id=0)

    # 初始化机器人
    JAKARobot = JAKARobot(ip="192.168.31.77")
    JAKARobot.open_mechanical()

    path_of_data = "core/HandEyeCalibrat/data"
    if not os.path.exists(path_of_data):
        os.mkdir(path_of_data)

    task = Thread(target=display, args=[])
    task.setDaemon(True)
    task.start()

    n = 0
    positions = list()
    intrinsics = list()

    while True:
        i = input()

        if i == 'b':
            # 释放内存s
            cv2.destroyAllWindows()
            break

        if i == 's':
            # 保存当前标定板图片
            cv2.imwrite(os.path.join(path_of_data, "{}_image.png".format(n)), color_image)

            # 记录当前机器人位置
            position = JAKARobot.get_tcp_position()

            if position is not None:
                positions.append(position)
            else:
                print("无法获取到机器人位置，程序退出！")
                break

            # 记录当前相机的内参
            color_intrinsics, distCoeffs = Camer.load_parameters()

            intrinsics.append([color_intrinsics, distCoeffs])
            n = n + 1
            print("第{}张记录成功".format(n))

    Camer.stop_stream()

    # 保存机器人位置
    # # 使用 'w' 模式打开文件，如果文件不存在会自动创建
    # with open('data/positions.txt', 'w') as f:
    #     # 将数据写入文件
    #     for item in positions:
    #         f.write(str(item) + '\n')
    if len(positions) > 0:
        with open(os.path.join(path_of_data, "positions.pkl"), 'wb') as f:
            dump(positions, f)

    # 保存相机参数
    if len(intrinsics) > 0:
        with open(os.path.join(path_of_data, "intrinsics.pkl"), 'wb') as f:
            dump(intrinsics, f)
