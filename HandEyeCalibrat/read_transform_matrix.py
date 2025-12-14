"""
[[ 0.99888115 -0.0392125  -0.02643529]
 [ 0.04706166  0.87922064  0.47408466]
 [ 0.0046524  -0.47479832  0.88008233]]
[[  10.90579308]
 [  78.67305194]
 [-162.27728229]]
"""

import pickle
import numpy as np

# 设置打印选项
np.set_printoptions(suppress=True)

if __name__ == "__main__":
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

    file_name = r'test/TRANS_MATRIX.txt'
    transform_matrix = np.zeros([4, 4])
    with open(file_name, "r") as f:
        for i in range(3):
            for j in range(3):
                data = f.readline()
                data = data.strip('\n')
                transform_matrix[i, j] = float(data)
        for i in range(3):
            data = f.readline()
            data = data.strip('\n')
            data = data[1:-1]  # 去掉前后的 [ 和 ]
            transform_matrix[i, 3] = float(data)
        transform_matrix[3, 3] = 1

    print(transform_matrix)
    """
    [[   0.99888115    0.0392125     0.02643529   10.90579308]
     [   0.04706166    0.87922064    0.47408466   78.67305194]
     [   0.0046524     0.47479832    0.88008233 -162.27728229]
     [   0.            0.            0.            1.        ]]
    """
