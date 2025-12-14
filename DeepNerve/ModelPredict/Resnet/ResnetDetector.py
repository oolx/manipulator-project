import torch
import numpy as np
from utils.torch_utils import select_device

import cv2

import resnet


class Detector:

    def __init__(self, weights='weights/best.pt', img_size=(640, 400)):
        self.weights = weights
        self.device = '0' if torch.cuda.is_available() else 'cpu'
        self.device = select_device(self.device)
        self.img_size = img_size
        model = resnet.resnet10(*self.img_size)
        state_dict = torch.load(weights, map_location=self.device)
        model.load_state_dict(state_dict)
        model.to(self.device).eval()
        model.half()
        # torch.save(model, 'test.pt')
        self.model = model
        self.threshold = 0.3

    @staticmethod
    def normalize(image):
        image = image.astype(np.float32)
        image = (image - image.mean())
        image /= image.std()
        return image

    def to_torch_tensor(self, img):
        """
        转换为torch.Tensor
        @param img:
        @return:
        """
        img = img[:, :, ::-1].transpose(2, 0, 1)
        img = np.ascontiguousarray(img)
        img = torch.from_numpy(img).to(self.device)
        img = img.half()  # 半精度
        if img.ndimension() == 3:
            img = img.unsqueeze(0)
        return img

    def preprocess(self, img):
        img0 = cv2.resize(img, self.img_size)

        img = cv2.resize(img, self.img_size)
        # 图像处理
        # 图像归一化
        img = self.normalize(img)
        # 转换为torch.Tensor
        img = self.to_torch_tensor(img)

        return img0, img

    def detect(self, im):
        img0, img = self.preprocess(im)

        predicted = self.model(img)[0]
        predicted = predicted.float()

        # 由torch.Tensor转为numpy数组
        predicted = predicted.cpu().detach().numpy()

        return img0, predicted
