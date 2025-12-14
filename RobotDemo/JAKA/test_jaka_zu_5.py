from Robot import JAKARobot
from time import sleep

if __name__ == "__main__":
    Robot = JAKARobot()

    Robot.open_mechanical()

    sleep(60)

    Robot.close_mechanical()
