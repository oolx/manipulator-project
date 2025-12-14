from core.trajectory import LinearPlan
from math import pi

if __name__ == "__main__":
    ARM_DEAFULT_JOINT_ANGLE = [0, -pi / 2, pi / 2, 0, 0, 0]
    ARM_TARGET_JOINT_ANGLE = [pi / 2, 0, pi, pi / 3, pi / 4, -pi / 2]
    Planer = LinearPlan(interval=0.01, accuracy='float64')
    theta_series = Planer.plan(ARM_DEAFULT_JOINT_ANGLE, ARM_TARGET_JOINT_ANGLE)
    print(theta_series.shape)
    print(theta_series)
