"""
坐标转换
"""
from numpy import float32, eye, array, copy, degrees, sin, cos, linalg, dot, cross, zeros
from scipy.spatial.transform import Rotation


# # 设置Numpy打印精度
# set_printoptions(precision=3, suppress=True)


class Transform:
    """
    坐标变换
    """

    def __init__(self):
        pass

    @staticmethod
    # 沿X轴平移
    def translation_x(dx):
        """
        沿X轴平移
        @param dx:
        @return:
        """
        return float32([
            [1, 0, 0, dx],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]])

    @staticmethod
    # 沿Y轴平移
    def translation_y(dy):
        """
        沿Y轴平移
        @param dy:
        @return:
        """
        return float32([
            [1, 0, 0, 0],
            [0, 1, 0, dy],
            [0, 0, 1, 0],
            [0, 0, 0, 1]])

    @staticmethod
    # 沿Z轴平移
    def translation_z(dz):
        """
        沿Z轴平移
        @param dz:
        @return:
        """
        return float32([
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, dz],
            [0, 0, 0, 1]])

    @staticmethod
    # 绕X轴旋转
    def rotate_x(gamma):
        """
        绕X轴旋转
        @param gamma:弧度
        @return:齐次矩阵
        """
        r_x = array([
            [1, 0, 0, 0],
            [0, cos(gamma), -sin(gamma), 0],
            [0, sin(gamma), cos(gamma), 0],
            [0, 0, 0, 1]])
        return r_x

        # 3x3 矩阵
        # return r_x[:3, :3]

    @staticmethod
    # 绕Y轴旋转
    def rotate_y(beta):
        """
        绕Y轴旋转
        @param beta:弧度
        @return:齐次矩阵
        """
        r_y = array([
            [cos(beta), 0, sin(beta), 0],
            [0, 1, 0, 0],
            [-sin(beta), 0, cos(beta), 0],
            [0, 0, 0, 1]])
        return r_y

        # 3x3 矩阵
        # return r_y[:3, :3]

    @staticmethod
    # 绕Z轴旋转
    def rotate_z(alpha):
        """
        绕Z轴旋转
        @param alpha:弧度
        @return:其次矩阵
        """
        r_z = array([
            [cos(alpha), -sin(alpha), 0, 0],
            [sin(alpha), cos(alpha), 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]])
        return r_z

        # 3x3 矩阵
        # return r_y[:3, :3]

    # # 绕X轴旋转
    # def rotate_x(gamma):
    #     """
    #     绕X轴旋转
    #     @param gamma:角度
    #     @return:
    #     """
    #     angle = radians(gamma)
    #     R_x = array([[1, 0, 0],
    #                  [0, cos(angle), -sin(angle)],
    #                  [0, sin(angle), cos(angle)]])
    #     return R_x
    #
    # # 绕Y轴旋转
    # def rotate_y(beta):
    #     """
    #     绕Y轴旋转
    #     @param beta:角度
    #     @return:
    #     """
    #     angle = radians(beta)
    #     R_y = array([
    #         [cos(angle), 0, sin(angle)],
    #         [0, 1, 0],
    #         [-sin(angle), 0, cos(angle)]])
    #     return R_y
    #
    # # 绕Z轴旋转
    # def rotate_z(alpha):
    #     """
    #     绕Z轴旋转
    #     @param alpha:角度
    #     @return:
    #     """
    #     angle = radians(alpha)
    #     R_z = array([
    #         [cos(angle), -sin(angle), 0],
    #         [sin(angle), cos(angle), 0],
    #         [0, 0, 1]])
    #
    #     return R_z

    @staticmethod
    # DH变换矩阵
    def dhmat(gamma, dx, alpha, dz):
        """
        DH变换矩阵
        :param gamma:绕X轴旋转角度
        :param dx:绕X轴平移距离
        :param alpha:绕Z轴旋转角度
        :param dz:绕Z轴平移距离
        :return:
        """
        result = Transform.rotate_x(gamma)
        result = result.dot(Transform.translation_x(dx))
        result = result.dot(Transform.rotate_z(alpha))
        result = result.dot(Transform.translation_z(dz))
        return result

    # @staticmethod
    # # 欧拉角转换为旋转矩阵
    # def euler2rmat(roll, pitch, yaw):
    #     """
    #     欧拉角转换为旋转矩阵
    #     @param roll:
    #     @param pitch:
    #     @param yaw:
    #     @return:
    #     """
    #     alpha, beta, gamma = yaw, pitch, roll
    #     cos_gamma = cos(gamma)
    #     sin_gamma = sin(gamma)
    #     cos_beta = cos(beta)
    #     sin_beta = sin(beta)
    #     cos_alpha = cos(alpha)
    #     sin_alpha = sin(alpha)
    #
    #     r11 = cos_alpha * cos_beta
    #     r12 = -sin_alpha * cos_gamma + sin_beta * sin_gamma * cos_alpha
    #     r13 = sin_alpha * sin_gamma + sin_beta * cos_alpha * cos_gamma
    #     r21 = sin_alpha * cos_beta
    #     r22 = sin_alpha * sin_beta * sin_gamma + cos_alpha * cos_gamma
    #     r23 = sin_alpha * sin_beta * cos_gamma - sin_gamma * cos_alpha
    #     r31 = -sin_beta
    #     r32 = sin_gamma * cos_beta
    #     r33 = cos_beta * cos_gamma
    #     return array([
    #         [r11, r12, r13],
    #         [r21, r22, r23],
    #         [r31, r32, r33]])

    @staticmethod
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

    # @staticmethod
    # # 旋转矩阵转换为欧拉角
    # def rmat2euler(rmat):
    #     """
    #     旋转矩阵转换为欧拉角
    #     @param rmat: 旋转矩阵
    #     @return:
    #     """
    #
    #     r11, r12, r13, r21, r22, r23, r31, r32, r33 = rmat.reshape(-1)
    #     if abs(r31) >= (1 - 0.000001):
    #         # 出现万向锁的问题
    #         if r31 < 0:
    #             gamma = 0
    #             beta = pi / 2
    #             alpha = atan2(r23, r22)
    #             return [[gamma, beta, alpha]]
    #         else:
    #             gamma = 0
    #             beta = -pi / 2
    #             alpha = atan2(-r23, r22)
    #             return [[gamma, beta, alpha]]
    #     else:
    #         # 正常求解
    #         cos_beta = sqrt(r32 * r32 + r33 * r33)
    #         cos_beta_list = [cos_beta, -cos_beta]
    #         rpy_list = []
    #         for cos_beta in cos_beta_list:
    #             beta = atan2(-r31, cos_beta)
    #             alpha = atan2(r21 / cos_beta, r11 / cos_beta)
    #             gamma = atan2(r32 / cos_beta, r33 / cos_beta)
    #             rpy_list.append([gamma, beta, alpha])
    #
    #         return rpy_list

    @staticmethod
    # 旋转矩阵转换为欧拉角(改用库函数写)
    def rmat2euler(rmat):
        """
        旋转矩阵转换为欧拉角
        @param rmat: 旋转矩阵
        @return:
        """
        rmat = Rotation.from_matrix(rmat)
        # euler = rmat.as_euler('xyz', degrees=True)
        euler = rmat.as_euler('xyz')

        return euler

    @staticmethod
    # 多个法向量转换为欧拉角列表
    def normal2eular(normals, base=None):
        """
        法向量转变为欧拉角
        1.循环遍历每个法向量。
        2.为了计算欧拉角，需要确定坐标系的三个基向量（x 轴、y 轴、z 轴）。
        因此，首先需要根据当前法向量求出 x 轴方向（即，法向量和默认 x 轴（[0.707, 0.707, 0]）的垂直向量）。
        3.然后，根据 x 轴方向和法向量求出 y 轴方向（即，两者的叉积）。
        4.接着，将 x 轴、y 轴和法向量组成的 3x3 矩阵作为旋转矩阵
        5.旋转矩阵转变为欧拉角
        @param normals:
        @param base:
        @return:
        """
        rxyz_list = list()
        x_t = array([0.707, 0.707, 0])
        for i in range(len(normals)):
            x_axis = x_t - dot(x_t, normals[i]) * normals[i]
            x_axis = x_axis / linalg.norm(x_axis)
            y_axis = cross(normals[i], x_axis)
            y_axis = y_axis / linalg.norm(y_axis)
            rmat = zeros([3, 3])
            rmat[:, 0] = x_axis
            rmat[:, 1] = y_axis
            rmat[:, 2] = normals[i]

            # 旋转
            if base is not None:
                matrix = Transform.euler2rmat(*base)
                rmat = matrix @ rmat

            # 旋转矩阵转变为欧拉角
            rxyz = Transform.rmat2euler(rmat)
            rxyz_list.append(rxyz)
        return rxyz_list

    @staticmethod
    def eular2normal(rxyz_list, base=None):
        """
        欧拉角变为法向量
        1.遍历给定的欧拉角列表
        2.对于每个欧拉角，将它转换为旋转矩阵 rmat
        3.如果给定了基准欧拉角，就将旋转矩阵右乘基准欧拉角的旋转矩阵的逆转置矩阵，从而进行相对旋转
        4.使用旋转矩阵的第三列作为法向量
        @param rxyz_list:
        @param base:
        @return:
        """
        normals = list()
        for rxyz in rxyz_list:
            # 将欧拉角转换为旋转矩阵
            rmat = Transform.euler2rmat(*rxyz)

            # 旋转
            if base is not None:
                matrix = Transform.euler2rmat(*base)
                rmat = rmat @ matrix.T

            # 使用旋转矩阵的第三列作为法向量
            normal = rmat[:, 2]
            normals.append(normal)

        return normals


class Posture:
    """
    设置位姿
    """

    def __init__(self):
        self.x = 0
        self.y = 0
        self.z = 0
        self.roll = 0
        self.pitch = 0
        self.yaw = 0
        # 旋转矩阵
        self.rmat = eye(3)

    # 设置位置
    def set_position(self, x, y, z):
        """
        设置位置
        @param x:
        @param y:
        @param z:
        @return:
        """
        self.x = x
        self.y = y
        self.z = z

    # 获取位置
    def get_position(self):
        """
        获取位置
        @return:
        """
        return [self.x, self.y, self.z]

    # 设置欧拉角
    def set_euler_angle(self, roll, pitch, yaw):
        """
        设置欧拉角
        @param roll:
        @param pitch:
        @param yaw:
        @return:
        """
        # 赋值欧拉角
        self.roll = roll
        self.pitch = pitch
        self.yaw = yaw
        # 更新旋转矩阵，欧拉角变为旋转矩阵
        self.rmat = Transform.euler2rmat(roll=self.roll, pitch=self.pitch, yaw=self.yaw)

    # 获取欧拉角
    def get_euler_angle(self):
        """
        获取欧拉角
        @return:
        """
        return [self.roll, self.pitch, self.yaw]

    # 设置旋转矩阵
    def set_rotation_matrix(self, rmat):
        """
        设置旋转矩阵
        @param rmat:
        @return:
        """
        self.rmat = copy(rmat)
        # 同步更新欧拉角，旋转矩阵变为欧拉角
        self.roll, self.pitch, self.yaw = Transform.rmat2euler(rmat)

    # 获取旋转矩阵
    def get_rotation_matrix(self):
        """
        获取旋转矩阵
        @return:
        """
        return Transform.euler2rmat(
            roll=self.roll, pitch=self.pitch, yaw=self.yaw)
        # return self.rmat

    # 设置变换矩阵
    def set_transform_matrix(self, tmat):
        """
        设置变换矩阵
        @param tmat:
        @return:
        """
        x, y, z = tmat[:3, 3].reshape(-1)
        self.set_position(x, y, z)
        rmat = tmat[:3, :3]
        self.set_rotation_matrix(rmat)

    # 获取变换矩阵
    def get_transform_matrix(self):
        """
        获取变换矩阵
        @return:
        """
        tmat = eye(4)
        tmat[0, 3] = self.x
        tmat[1, 3] = self.y
        tmat[2, 3] = self.z
        tmat[:3, :3] = self.rmat
        return tmat

    # 打印位姿
    def print_posture(self):
        """
        打印位姿
        @return:
        """
        params = [self.x, self.y, self.z, degrees(self.roll),
                  degrees(self.pitch), degrees(self.yaw)]
        print("Pose x={:.3f}, y={:.3f}, z={:.3f}, roll={:.3f}, pitch={:.3f}, yaw={:.3f}]".format(*params))

    def __str__(self):
        # np.degree ()的使用 将弧度转化为角度
        params = [self.x, self.y, self.z, degrees(self.roll),
                  degrees(self.pitch), degrees(self.yaw)]
        return "Pose x={:.3f}, y={:.3f}, z={:.3f}, roll={:.3f}, pitch={:.3f}, yaw={:.3f}]".format(*params)
