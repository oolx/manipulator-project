from openni import openni2
from openni import _openni2 as c_api
from numpy import array, uint8, ndarray, uint16, float32
from pickle import load
import cv2


class AstraPro:
    # 彩图的像素格式， 颜色空间为RGB
    COLOR_PIXEL_FORMAT = c_api.OniPixelFormat.ONI_PIXEL_FORMAT_RGB888
    # 深度图的像素格式, Uint16格式，单位是1mm
    DEPTH_PIXEL_FORMAT = c_api.OniPixelFormat.ONI_PIXEL_FORMAT_DEPTH_1_MM
    # IR图像素格式，色彩空间为RGB
    IR_PIXEL_FORMAT = c_api.OniPixelFormat.ONI_PIXEL_FORMAT_RGB888

    img_width = 640
    img_height = 480
    fps = 30

    def __init__(self):
        self.enable_stream = False

        # OpenNI2初始化
        openni2.initialize()

        # 打开一个设备
        self.dev = openni2.Device.open_any()

    @staticmethod
    def get_depth_scale():
        # 从文件中读取列表
        with open('core/CameraClibrat/test/depth_scale.pkl', 'rb') as f:
            depth_scale = load(f)
        return depth_scale

    def load_parameters(self):
        # 从文件中读取列表
        with open('core/CameraClibrat/test/intrinsics.pkl', 'rb') as f:
            saved_list = load(f)
            intrinsics = array(saved_list)
        with open('core/CameraClibrat/test/distCoeffs.pkl', 'rb') as f:
            saved_list = load(f)
            distCoeffs = array(saved_list)

        self.fx = intrinsics[0, 0]
        self.fy = intrinsics[1, 1]
        self.cx = intrinsics[0, 2]
        self.cy = intrinsics[1, 2]

        # 相机的畸变系数
        self.distCoeffs = array(distCoeffs)

        return [[self.fx, self.fy, self.cx, self.cy], self.distCoeffs]

    def init_stream(self, enable_color=False, enable_depth=False, enable_infrared=False):
        if enable_color:
            # 配置RGB通道
            video_mode = c_api.OniVideoMode(pixelFormat=self.COLOR_PIXEL_FORMAT, resolutionX=self.img_width, resolutionY=self.img_height, fps=self.fps)
            # video_mode = c_api.OniVideoMode(pixelFormat=self.COLOR_PIXEL_FORMAT, resolutionX=1920, resolutionY=1080, fps=30)
            self.color_stream = self.dev.create_color_stream()
            self.color_stream.set_video_mode(video_mode)
            self.enable_stream = True
        if enable_depth:
            # 配置深度通道
            video_mode = c_api.OniVideoMode(pixelFormat=self.DEPTH_PIXEL_FORMAT, resolutionX=self.img_width, resolutionY=self.img_height, fps=self.fps)
            # video_mode = c_api.OniVideoMode(pixelFormat=self.DEPTH_PIXEL_FORMAT, resolutionX=1280, resolutionY=1024, fps=30)
            self.depth_stream = self.dev.create_depth_stream()
            self.depth_stream.set_video_mode(video_mode)
            self.enable_stream = True
        if enable_infrared:
            # 配置红外通道
            video_mode = c_api.OniVideoMode(pixelFormat=self.IR_PIXEL_FORMAT, resolutionX=self.img_width, resolutionY=self.img_height, fps=self.fps)
            # video_mode = c_api.OniVideoMode(pixelFormat=self.IR_PIXEL_FORMAT, resolutionX=1280, resolutionY=1024, fps=30)
            self.infrared_stream = self.dev.create_ir_stream()
            self.infrared_stream.set_video_mode(video_mode)
            self.enable_stream = True

    def start_stream(self):
        if self.enable_stream:
            if hasattr(self, "depth_stream"):
                # 深度图对齐彩图
                self.dev.set_image_registration_mode(openni2.IMAGE_REGISTRATION_DEPTH_TO_COLOR)
                # 设置深度图与RGB图同步
                self.dev.set_depth_color_sync_enabled(True)

            if hasattr(self, 'color_stream'):
                self.color_stream.start()
            if hasattr(self, 'depth_stream'):
                self.depth_stream.start()
            if hasattr(self, 'infrared_stream'):
                self.infrared_stream.start()

    def start_uvc_stream(self, capture_id):
        # 创建VideoCapture
        self.uvc_stream = cv2.VideoCapture(capture_id)
        # 设置图像宽度
        self.uvc_stream.set(cv2.CAP_PROP_FRAME_WIDTH, self.img_width)
        # self.uvc_stream.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)

        # 设置图像高度
        self.uvc_stream.set(cv2.CAP_PROP_FRAME_HEIGHT, self.img_height)
        # self.uvc_stream.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

        # 设置帧率
        self.uvc_stream.set(cv2.CAP_PROP_FPS, self.fps)
        # 设置编码方式
        self.uvc_stream.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc('M', 'J', 'P', 'G'))
        # 设置视频缓冲区
        self.uvc_stream.set(cv2.CAP_PROP_BUFFERSIZE, 2)

    def stop_stream(self):
        # 释放OpenNI2设备
        openni2.unload()
        self.dev.close()
        # 释放VideoCapture
        if hasattr(self, "uvc_stream"):
            self.uvc_stream.release()

    def read_uvc_img(self):
        # 通过OpenCV读取彩图
        ret, uvc_img = self.uvc_stream.read()

        return uvc_img

    def read_color_img(self):
        # 通过OpenNI2读取彩图
        color_frame = self.color_stream.read_frame()
        # 彩图帧转换为彩图-BGR色彩空间
        # 转换为Numpy的数组
        color_img = uint8(color_frame.get_buffer_as_uint8()).reshape([color_frame.height, color_frame.width, 3])[:, :, ::-1]
        # 通过OpenNI2获取的数据是水平镜像的, 需要反转
        color_img = color_img[:, ::-1]

        return color_img

    def read_depth_img(self):
        depth_frame = self.depth_stream.read_frame()
        # 深度图帧转换为深度图-float32
        depth_frame_data = depth_frame.get_buffer_as_uint16()
        depth_img = ndarray((depth_frame.height, depth_frame.width), dtype=uint16, buffer=depth_frame_data)
        depth_img = float32(depth_img)
        # Astra S / Pro获取的数据是水平镜像的, 需要反转
        depth_img = depth_img[:, ::-1]

        return depth_img

    def read_ir_img(self):
        ir_frame = self.infrared_stream.read_frame()
        # 彩图帧转换为彩图-BGR色彩空间
        # 转换为Numpy的数组
        ir_img = uint8(ir_frame.get_buffer_as_uint8()).reshape([ir_frame.height, ir_frame.width, 3])[:, :, ::-1]
        # Astra S / Pro获取的数据是水平镜像的, 需要反转
        ir_img = ir_img[:, ::-1]

        #     # 转换为灰度图
        #     ir_gray = cv2.cvtColor(ir_img, cv2.COLOR_BGR2GRAY)
        #     # 直方图均衡化
        #     ir_gray = cv2.equalizeHist(ir_gray)
        #     ir_img = cv2.cvtColor(ir_gray, cv2.COLOR_GRAY2BGR)
        return ir_img
