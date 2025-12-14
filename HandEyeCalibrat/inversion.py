import pickle
import os
import cv2
import numpy as np
from core.Utilities.transform import Transform, Posture


def get_matrix(x, y, z, roll, pitch, yaw):
    """
    获取变换矩阵
    @return:
    """
    tmat = np.eye(4)
    tmat[0, 3] = x
    tmat[1, 3] = y
    tmat[2, 3] = z
    tmat[:3, :3] = Transform.euler2rmat(roll, pitch, yaw)
    return tmat


# 设置打印选项
np.set_printoptions(suppress=True)
if __name__ == "__main__":
    path_of_data = "data"
    path_of_output = "test"
    if not os.path.exists(path_of_output):
        os.mkdir(path_of_output)

    # 读取位置列表
    # 从文件中读取列表
    with open(os.path.join(path_of_data, "positions.pkl"), 'rb') as f:
        positions = pickle.load(f)

    # 读取参数列表
    # 从文件中读取列表
    with open(os.path.join(path_of_data, "intrinsics.pkl"), 'rb') as f:
        intrinsics = pickle.load(f)

    # 从文件中读取列表
    with open('test/T_cam_robot.pkl', 'rb') as f:
        saved_list = pickle.load(f)
        T_cam_robot = np.array(saved_list)
    with open('test/T_robot_cam.pkl', 'rb') as f:
        saved_list = pickle.load(f)
        T_robot_cam = np.array(saved_list)

    transform_matrix = np.eye(4)
    transform_matrix[:3, :3] = T_cam_robot
    transform_matrix[:3, 3] = T_robot_cam.reshape(-1)
    print(transform_matrix)

    Posture = Posture()
    for i in range(len(positions)):
        # 图像
        color_image = cv2.imread(os.path.join(path_of_data, '{}_image.png'.format(i)))

        # 对应相机参数
        color_intrinsics, distCoeffs = intrinsics[i]
        fx = color_intrinsics[0]
        fy = color_intrinsics[1]
        cx = color_intrinsics[2]
        cy = color_intrinsics[3]

        # 相机内参矩阵
        camera_intrinsics_matrix = np.array([[fx, 0, cx], [0, fy, cy], [0, 0, 1]])

        column_num = 11
        row_num = 8
        corner_num = column_num * row_num
        column_index, row_index = np.meshgrid(range(row_num), range(column_num))
        column_index = column_index.reshape(-1)
        row_index = row_index.reshape(-1)

        ceil_size = 30
        corner_x = column_index * ceil_size
        corner_y = row_index * ceil_size
        world_posi = np.hstack((corner_x.reshape(-1, 1), corner_y.reshape(-1, 1), np.zeros((corner_num, 1))))

        # important
        # 在一幅图像中找到标定板的角点
        # 第一个参数是输入的图像，第二个参数是标定板的尺寸，表示标定板的行数和列数
        # 找到了角点，返回值 retval 会被设置为 True，否则为 False。
        # corners 是一个二维数组，表示找到的角点坐标
        retval, corners = cv2.findChessboardCorners(color_image, (8, 11))

        retval, rvec, tvec, sda = cv2.solvePnPRansac(world_posi, corners, camera_intrinsics_matrix, distCoeffs)
        # rvec 和 tvec 中分别是旋转向量和平移向量

        # 相机位姿
        camera_posture = [tvec[0, 0], tvec[1, 0], tvec[2, 0], rvec[0, 0], rvec[1, 0], rvec[2, 0]]
        print(camera_posture)
        camera_posture_matrix = get_matrix(*camera_posture)

        # print(camera_posture_matrix)

        # 获取变换矩阵
        transform_matrix = np.dot(camera_posture_matrix, transform_matrix)

        # 从矩阵转变为tcp位姿
        Posture.set_transform_matrix(transform_matrix)

        print(Posture)
        print(positions[i])
