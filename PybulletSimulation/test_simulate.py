from Robot import UR5SimulateRobot
from time import sleep

if __name__ == "__main__":
    Robot = UR5SimulateRobot()

    Robot.open_mechanical()

    sleep(60)

    Robot.close_mechanical()
