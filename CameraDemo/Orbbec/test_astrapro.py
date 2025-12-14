from Orbbec import AstraPro
from numpy import hstack
import cv2

if __name__ == "__main__":
    AstraPro = AstraPro()

    AstraPro.init_stream(enable_depth=True, enable_infrared=True)

    AstraPro.start_uvc_stream(capture_id=0)

    AstraPro.start_stream()

    # 创建窗口
    cv2.namedWindow('Test', cv2.WINDOW_NORMAL)

    while True:
        if cv2.waitKey(1) == 27:
            break

        color_img = AstraPro.read_uvc_img()
        depth_img = AstraPro.read_depth_img()
        infrared_img = AstraPro.read_ir_img()

        # 将深度图可视化，创建colormap, 转换为8bit整数
        # 热力图
        # depth_colormap = cv2.applyColorMap(cv2.convertScaleAbs(depth_img, alpha=0.03), cv2.COLORMAP_HOT)
        # 灰度图
        # depth_colormap = cv2.cvtColor(cv2.convertScaleAbs(depth_img, alpha=255.0 / max(depth_img)), cv2.COLOR_GRAY2RGB)
        # 彩虹图
        depth_colormap = cv2.applyColorMap(cv2.convertScaleAbs(depth_img, alpha=0.03), cv2.COLORMAP_RAINBOW)

        # depth_colormap = cv2.applyColorMap(cv2.convertScaleAbs(depth_img, alpha=0.5), cv2.COLORMAP_JET)

        img = hstack((color_img, depth_colormap))
        img = hstack((img, infrared_img))

        # 调整窗口大小以适应图像大小
        cv2.resizeWindow('Test', img.shape[1], img.shape[0])

        # 显示图片
        cv2.imshow('Test', img)

    # 释放内存
    cv2.destroyAllWindows()
