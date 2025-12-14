from scipy.spatial.transform import Rotation
from numpy import array
import cv2


# 欧拉角转换为旋转矩阵(改用库函数写)
def euler2rmat(roll, pitch, yaw):
    """
    欧拉角转换为旋转矩阵
    @param roll:
    @param pitch:
    @param yaw:
    @return:
    """
    quaternion = Rotation.from_euler('xyz', [roll, pitch, yaw])
    matrix = quaternion.as_matrix()
    return matrix


def get_matrix_of_posture(posture):
    """
    获取机器人位姿的旋转矩阵和平移矩阵
    :param posture:机器人位姿
    :return:
    """
    x, y, z, rx, ry, rz = posture
    # 旋转矩阵
    rmat = euler2rmat(roll=rx, pitch=ry, yaw=rz)
    # 平移矩阵
    tmat = array([x, y, z])

    return rmat, tmat


def get_matrix_of_camera(rvec, tvec):
    """
    获取相机位姿的旋转矩阵和平移矩阵
    :param rvec: 旋转向量
    :param tvec: 平移向量
    :return:
    """
    # 将旋转向量转换为旋转矩阵
    rmat, _ = cv2.Rodrigues(rvec)
    # 平移矩阵
    tmat = array([tvec[0], tvec[1], tvec[2]])

    return rmat, tmat
