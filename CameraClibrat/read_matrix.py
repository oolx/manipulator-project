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
    with open('test/intrinsics.pkl', 'rb') as f:
        saved_list = pickle.load(f)
        intrinsics = np.array(saved_list)
    with open('test/distCoeffs.pkl', 'rb') as f:
        saved_list = pickle.load(f)
        distCoeffs = np.array(saved_list)

    print(intrinsics)
    print(distCoeffs)

    file_name = r'test/CAMERA_MATRIX.txt'
    intrinsics = np.zeros([3, 3])
    distCoeffs = np.zeros([5])
    with open(file_name, "r") as f:
        for i in range(3):
            for j in range(3):
                data = f.readline()
                data = data.strip('\n')
                intrinsics[i, j] = float(data)
        for i in range(5):
            data = f.readline()
            data = data.strip('\n')
            distCoeffs[i] = float(data)

    print(intrinsics)
    print(distCoeffs)
