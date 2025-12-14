from ResnetDetector import Detector
import cv2


def plot_point(image, predicted):
    for i in range(len(predicted)):
        y, x = predicted[i]
        cv2.circle(image, (int(x), int(y)), 1, (0, 0, 0), 1)  # 标出中心点
    return image


if __name__ == '__main__':
    Detector = Detector(weights="weights/epoch200_20221213_162510.pth")

    # 读取摄像头
    cap = cv2.VideoCapture(0)
    try:
        while True:
            ret, img = cap.read()
            if ret:
                images, predicted = Detector.detect(img)

                # 一维变为二维点（y,x）
                predicted = predicted.reshape(9, 2)[::-1]

                image = plot_point(images, predicted)
                # 显示图片
                cv2.imshow('Detector', image)

            if cv2.waitKey(1) == 27:
                break

        # 释放内存
        cv2.destroyAllWindows()

    except Exception as e:
        print(e)
