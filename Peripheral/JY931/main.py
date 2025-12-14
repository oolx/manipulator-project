from WitSensor.sensor import JY931
from time import sleep

if __name__ == "__main__":
    dev = JY931()
    dev.connect(port='COM3', baud_rate=921600)
    dev.start_read_stream(debug=True)
    while True:
        sleep(1)