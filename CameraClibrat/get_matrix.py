import cv2
import numpy as np
import glob
from matplotlib import pyplot
from pickle import dump
import os

np.set_printoptions(precision=3, suppress=True)


def calculate_difference(matrix_list):
    diff_list = list()
    for i in range(1, len(matrix_list)):
        # 计算矩阵的变化值
        delta_matrix = matrix_list[i] - matrix_list[i - 1]
        # 计算矩阵的二范数
        delta_value = np.linalg.norm(delta_matrix)
        diff_list.append(delta_value)
    return diff_list


if __name__ == "__main__":
    path_of_data = "data"
    path_of_output = "test"
    if not os.path.exists(path_of_output):
        os.mkdir(path_of_output)

    # 设置寻找亚像素角点的参数，
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)  # 阈值

    # 棋盘格模板规格
    w, h = 11, 8

    objp = np.zeros((w * h, 3), np.float32)
    objp[:, :2] = np.mgrid[0:w, 0:h].T.reshape(-1, 2) * 30

    # 储存棋盘格角点的世界坐标和图像坐标对
    objectPoints, imagePoints = [], []

    # 遍历所有保存的相机图像数据
    retval_list, matrix_list, dist_list = [], [], []
    i = 0
    for fname in glob.glob('{}/*_image.png'.format(path_of_data)):
        # 读取图片并转换为灰度图像
        color_image = cv2.imread(fname)
        gray_image = cv2.cvtColor(color_image, cv2.COLOR_BGR2GRAY)
        # 查找棋盘格角点
        retval, corners = cv2.findChessboardCorners(gray_image, (w, h), None)
        cv2.drawChessboardCorners(color_image, (11, 8), corners, retval)
        cv2.imwrite('{}/{}_image.png'.format(path_of_output, i), color_image)
        i = i + 1
        # 如果找到足够点对，将其存储起来
        if retval is True:
            # 在原角点的基础上寻找亚像素角点
            cv2.cornerSubPix(gray_image, corners, (11, 11), (-1, -1), criteria)
            # 追加进入世界三维点和平面二维点中
            objectPoints.append(objp)
            imagePoints.append(corners)

        # 标定
        # retval, cameraMatrix, distCoeffs, rvecs, tvecs = cv2.calibrateCamera(objectPoints, imagePoints, imageSize, cameraMatrix, distCoeffs, flags=0)
        retval, cameraMatrix, distCoeffs, rvecs, tvecs = cv2.calibrateCamera(objectPoints, imagePoints, gray_image.shape[::-1], None, None)
        retval_list.append(retval)
        matrix_list.append(cameraMatrix)
        dist_list.append(distCoeffs.flatten())  # (k_1,k_2,p_1,p_2,k_3)

    matrix_diffs = calculate_difference(matrix_list)
    dist_diffs = calculate_difference(dist_list)

    ax = pyplot.axes()

    ax.plot(list(range(len(matrix_diffs))), matrix_diffs)

    ax.plot(list(range(len(dist_diffs))), dist_diffs)

    pyplot.show()

    txt_file_path = os.path.join(path_of_output, "CAMERA_MATRIX.txt")
    with open(txt_file_path, "w") as f:
        for i in range(3):
            for j in range(3):
                f.write(str(matrix_list[-1][i, j]) + '\n')
        for i in range(5):
            f.write(str(dist_list[-1][i]) + '\n')

    with open(os.path.join(path_of_output, "intrinsics.pkl"), 'wb') as f:
        dump(matrix_list[-1].tolist(), f)

    with open(os.path.join(path_of_output, "distCoeffs.pkl"), 'wb') as f:
        dump(dist_list[-1].tolist(), f)
