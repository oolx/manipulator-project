from clibrate import get_matrix_of_posture, get_matrix_of_camera
from numpy import array, meshgrid, hstack, zeros
from pickle import load, dump
import os
import cv2

if __name__ == "__main__":

    path_of_data = "data"
    path_of_output = "test"
    if not os.path.exists(path_of_output):
        os.mkdir(path_of_output)

    # 读取位置列表
    # 从文件中读取列表
    with open(os.path.join(path_of_data, "positions.pkl"), 'rb') as f:
        positions = load(f)

    # 读取参数列表
    # 从文件中读取列表
    with open(os.path.join(path_of_data, "intrinsics.pkl"), 'rb') as f:
        intrinsics = load(f)

    cam_R = list()
    cam_T = list()
    tcp_R = list()
    tcp_T = list()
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
        camera_intrinsics_matrix = array([[fx, 0, cx], [0, fy, cy], [0, 0, 1]])

        column_num = 11
        row_num = 8
        corner_num = column_num * row_num
        column_index, row_index = meshgrid(range(row_num), range(column_num))
        column_index = column_index.reshape(-1)
        row_index = row_index.reshape(-1)

        ceil_size = 30
        corner_x = column_index * ceil_size
        corner_y = row_index * ceil_size
        world_posi = hstack((corner_x.reshape(-1, 1), corner_y.reshape(-1, 1), zeros((corner_num, 1))))

        # important
        # 在一幅图像中找到标定板的角点
        # 第一个参数是输入的图像，第二个参数是标定板的尺寸，表示标定板的行数和列数
        # 找到了角点，返回值 retval 会被设置为 True，否则为 False。
        # corners 是一个二维数组，表示找到的角点坐标
        retval, corners = cv2.findChessboardCorners(color_image, (8, 11))
        cv2.drawChessboardCorners(color_image, (11, 8), corners, retval)
        cv2.imwrite('{}/{}_image.png'.format(path_of_output, i), color_image)

        retval, rvec, tvec, sda = cv2.solvePnPRansac(world_posi, corners, camera_intrinsics_matrix, distCoeffs)
        # rvec 和 tvec 中分别是旋转向量和平移向量

        # 相机坐标系与标定板坐标系之间的变换矩阵
        rmat, tmat = get_matrix_of_camera(rvec, tvec)
        cam_R.append(rmat)
        cam_T.append(tmat)

        # 计算机器人末端的位置矩阵
        rmat, tmat = get_matrix_of_posture(positions[i])

        tcp_R.append(rmat)
        tcp_T.append(tmat)

    T_cam_robot, T_robot_cam = cv2.calibrateHandEye(tcp_R, tcp_T, cam_R, cam_T, method=cv2.CALIB_HAND_EYE_TSAI)

    print(T_cam_robot)
    print(T_robot_cam)

    txt_file_path = os.path.join(path_of_output, "TRANS_MATRIX.txt")
    with open(txt_file_path, "w") as f:
        for i in range(3):
            for j in range(3):
                f.write(str(T_cam_robot[i, j]) + '\n')
        for i in range(3):
            f.write(str(T_robot_cam[i]) + '\n')

    with open(os.path.join(path_of_output, "T_cam_robot.pkl"), 'wb') as f:
        dump(T_cam_robot.tolist(), f)

    with open(os.path.join(path_of_output, "T_robot_cam.pkl"), 'wb') as f:
        dump(T_robot_cam.tolist(), f)
