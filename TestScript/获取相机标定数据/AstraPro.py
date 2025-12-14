from core.CameraDemo.Orbbec import AstraPro
from threading import Thread
import cv2
import os


def display():
    global color_image
    while True:
        if cv2.waitKey(1) == 27:
            break
        color_image = AstraPro.read_uvc_img()

        retval, corners = cv2.findChessboardCorners(color_image, (8, 11))
        images = color_image.copy()
        cv2.drawChessboardCorners(images, (11, 8), corners, retval)

        # 显示图片
        # 将窗口设置为始终置于顶层
        cv2.imshow('CameraClibrat', images)
        cv2.setWindowProperty("CameraClibrat", cv2.WND_PROP_TOPMOST, 1)

    # 释放内存
    cv2.destroyAllWindows()


color_image = None

if __name__ == "__main__":
    # 初始化相机
    AstraPro = AstraPro()

    AstraPro.start_uvc_stream(capture_id=0)

    path_of_data = "core/CameraClibrat/data"
    if not os.path.exists(path_of_data):
        os.mkdir(path_of_data)

    task = Thread(target=display, args=[])
    task.setDaemon(True)
    task.start()

    n = 0
    while True:
        i = input()

        if i == 'b':
            # 释放内存s
            cv2.destroyAllWindows()
            break

        if i == 's':
            # 保存当前标定板图片
            cv2.imwrite(os.path.join(path_of_data, "{}_image.png".format(n)), color_image)

            n = n + 1
            print("第{}张记录成功".format(n))

    AstraPro.stop_stream()
