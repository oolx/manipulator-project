from YOLODetector import Detector
import cv2


def plot_bboxes(image, bboxes, line_thickness=None):
    # Plots one bounding box on image img
    tl = line_thickness or round(
        0.002 * (image.shape[0] + image.shape[1]) / 2) + 1  # line/font thickness
    for (x1, y1, x2, y2, cls_id, pos_id) in bboxes:
        if cls_id in ['person']:
            color = (0, 0, 255)
        else:
            color = (0, 255, 0)
        c1, c2 = (x1, y1), (x2, y2)
        cv2.rectangle(image, c1, c2, color, thickness=tl, lineType=cv2.LINE_AA)
        tf = max(tl - 1, 1)  # font thickness
        t_size = cv2.getTextSize(cls_id, 0, fontScale=tl / 3, thickness=tf)[0]
        c2 = c1[0] + t_size[0], c1[1] - t_size[1] - 3
        cv2.rectangle(image, c1, c2, color, -1, cv2.LINE_AA)  # filled
        cv2.putText(image, '{} ID-{}'.format(cls_id, pos_id), (c1[0], c1[1] - 2), 0, tl / 3,
                    [225, 255, 255], thickness=tf, lineType=cv2.LINE_AA)

    return image


if __name__ == '__main__':
    Detector = Detector(weights="weights/mask.pt")

    # 读取摄像头
    cap = cv2.VideoCapture(0)
    try:
        while True:
            ret, img = cap.read()
            if ret:
                im, pred_boxes = Detector.detect(img)

                image = plot_bboxes(im, pred_boxes)
                # 显示图片
                cv2.imshow('Detector', image)

            if cv2.waitKey(1) == ord('q'):
                break

        # 释放内存
        cv2.destroyAllWindows()

    except Exception as e:
        print(e)
