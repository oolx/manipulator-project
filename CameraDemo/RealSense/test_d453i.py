from RealSense import RealSenseD453i
from numpy import hstack
import cv2


if __name__ == "__main__":
    DepthCamera = RealSenseD453i()
    DepthCamera.init_stream(enable_color=True, enable_depth=True)
    DepthCamera.start_stream()

    color_intrinsics, distCoeffs = DepthCamera.load_parameters()

    while True:
        color_img = DepthCamera.read_color_img()
        depth_img = DepthCamera.read_depth_img()

        # 将深度图可视化，创建colormap, 转换为8bit整数
        # 热力图
        # depth_colormap = cv2.applyColorMap(cv2.convertScaleAbs(depth_img, alpha=0.03), cv2.COLORMAP_HOT)
        # 灰度图
        # depth_colormap = cv2.cvtColor(cv2.convertScaleAbs(depth_img, alpha=255.0 / max(depth_img)), cv2.COLOR_GRAY2RGB)
        # 彩虹图
        depth_colormap = cv2.applyColorMap(cv2.convertScaleAbs(depth_img, alpha=0.03), cv2.COLORMAP_RAINBOW)

        # depth_colormap = cv2.applyColorMap(cv2.convertScaleAbs(depth_img, alpha=0.5), cv2.COLORMAP_JET)

        # 将RGB彩图与深度图横向拼接到一起
        images = hstack((color_img, depth_colormap))

        # 显示图片
        # cv2.namedWindow('RealSense', cv2.WINDOW_AUTOSIZE)
        cv2.imshow('RealSense', images)

        if cv2.waitKey(1) == 27:
            break
        # 释放内存
    cv2.destroyAllWindows()
