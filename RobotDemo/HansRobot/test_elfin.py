from Robot import ElfinRobot
from time import sleep

if __name__ == "__main__":
    Robot = ElfinRobot:()

    Robot.open_mechanical()

    sleep(60)

    Robot.close_mechanical()
