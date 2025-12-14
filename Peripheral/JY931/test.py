from pybulle_simulation.Robot import SimulateRobot

from WitSensor.sensor import JY931

from time import sleep

from math import radians

if __name__ == "__main__":
    dev = JY931()
    dev.connect(port='COM3', baud_rate=921600)
    dev.start_read_stream()

    Robot = SimulateRobot()

    Robot.open_mechanical()

    x, y, z, rx, ry, rz = Robot.default_position

    sleep(1)
    while True:
        angle = [radians(value) for value in dev.read_angle_data()]
        Robot.servo_move(end_pos=[x, y, z, *angle])
