import cv2
import numpy as np
import glob
import os
from pickle import dump

if __name__ == "__main__":
    path_of_data = "data"
    path_of_output = "test"
    if not os.path.exists(path_of_output):
        os.mkdir(path_of_output)

    # 棋盘格模板规格
    board_size = (11, 8)
    square_size = 30  # 单位毫米

    objp = np.zeros((board_size[0] * board_size[1], 3), np.float32)
    objp[:, :2] = np.mgrid[0:board_size[0], 0:board_size[1]].T.reshape(-1, 2) * square_size

    # 储存棋盘格角点的世界坐标和图像坐标对
    objectPoints, imagePoints = [], []

    for fname in glob.glob('{}/*_image.png'.format(path_of_data)):
        # 读取图片并转换为灰度图像
        color_image = cv2.imread(fname)
        gray_image = cv2.cvtColor(color_image, cv2.COLOR_BGR2GRAY)
        # 查找棋盘格角点
        retval, corners = cv2.findChessboardCorners(gray_image, board_size, None)
        # 如果找到足够点对，将其存储起来
        # 追加进入世界三维点和平面二维点中
        objectPoints.append(objp)
        imagePoints.append(corners)

    # 标定
    # retval, cameraMatrix, distCoeffs, rvecs, tvecs = cv2.calibrateCamera(objectPoints, imagePoints, imageSize, cameraMatrix, distCoeffs, flags=0)
    retval, cameraMatrix, distCoeffs, rvecs, tvecs = cv2.calibrateCamera(objectPoints, imagePoints, gray_image.shape[::-1], None, None)

    # 计算每个棋盘格中心的3D坐标
    objp_size = square_size * (board_size[0] - 1)
    obj_points_center = np.array([0.5 * objp_size, 0.5 * objp_size, 0])
    world_points = []
    for i in range(len(objectPoints)):
        points_3d = []
        for j in range(len(objectPoints[i])):
            x, y, z = objectPoints[i][j]
            point_3d = np.array([x, y, z]) - obj_points_center
            points_3d.append(point_3d)
        world_points.append(points_3d)

    # 计算标定板上每个物体在真实世界坐标系下的距离
    obj_distance = []
    for i in range(len(objectPoints)):
        distance_values = []
        for j in range(len(objectPoints[i])):
            for k in range(j + 1, len(objectPoints[i])):
                distance = np.linalg.norm(world_points[i][j] - world_points[i][k])
                distance_values.append(distance)
        obj_distance.append(distance_values)

    # 计算每个物体在真实世界坐标系下的平均距离
    obj_distance_mean = []
    for i in range(len(objectPoints)):
        obj_distance_mean.append(np.mean(obj_distance[i]))

    # 计算深度比例尺
    depth_scale = obj_distance_mean[0] / objp_size

    with open(os.path.join(path_of_output, "depth_scale.pkl"), 'wb') as f:
        dump(depth_scale, f)
