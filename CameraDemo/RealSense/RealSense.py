from pyrealsense2 import pipeline, config, stream, align, format
from numpy import asanyarray, array


class RealSenseD453i:
    img_width = 640
    img_height = 480
    fps = 30

    def __init__(self):
        self.pipeline = pipeline()
        self.config = config()
        self.enable_stream = False

    def load_parameters(self):
        # 获取新帧[深度图 + RGB彩图]
        frames = self.pipeline.wait_for_frames()
        # 获取对齐帧
        aligned_frames = self.align.process(frames)
        # 读取RGB彩图
        color_frame = aligned_frames.get_color_frame()
        if not color_frame:
            return None
        color_intrinsics = color_frame.profile.as_video_stream_profile().intrinsics
        self.fx = color_intrinsics.fx
        self.fy = color_intrinsics.fy
        self.cx = color_intrinsics.ppx
        self.cy = color_intrinsics.ppy
        # 相机的畸变系数
        self.distCoeffs = array(color_intrinsics.coeffs)
        return [[self.fx, self.fy, self.cx, self.cy], self.distCoeffs]

    def init_stream(self, enable_color=False, enable_depth=False, enable_infrared=False):
        if enable_color:
            # 配置RGB通道
            self.config.enable_stream(stream.color, self.img_width, self.img_height, format.bgr8, self.fps)
            self.enable_stream = True
        if enable_depth:
            # 配置深度通道
            self.config.enable_stream(stream.depth, self.img_width, self.img_height, format.z16, self.fps)
            self.enable_stream = True
        if enable_infrared:
            # 配置红外通道
            self.config.enable_stream(stream.infrared, self.img_width, self.img_height, format.bgr8, self.fps)
            self.enable_stream = True

    def start_stream(self):
        if self.enable_stream:
            # 对齐
            self.align = align(stream.color)
            # 开启数据流
            self.pipeline.start(self.config)
        else:
            print("数据流未初始化, 或初始化不成功。")

    def stop_stream(self):
        self.pipeline.stop()

    def read_color_img(self):
        # 获取新帧[深度图 + RGB彩图]
        frames = self.pipeline.wait_for_frames()
        # 获取对齐帧
        aligned_frames = self.align.process(frames)
        # 读取RGB彩图
        color_frame = aligned_frames.get_color_frame()
        if not color_frame:
            return None
        color_image = asanyarray(color_frame.get_data())
        return color_image

    def read_depth_img(self):
        # 获取新帧[深度图 + RGB彩图]
        frames = self.pipeline.wait_for_frames()
        # 获取对齐帧
        aligned_frames = self.align.process(frames)
        # 深度图
        depth_frame = aligned_frames.get_depth_frame()
        if not depth_frame:
            return None
        depth_image = asanyarray(depth_frame.get_data())

        return depth_image

    def read_ir_img(self):
        # 获取新帧[深度图 + RGB彩图]
        frames = self.pipeline.wait_for_frames()
        # 获取对齐帧
        aligned_frames = self.align.process(frames)
        # ir图
        ir_frame = aligned_frames.get_infrared_frame(0)
        if not ir_frame:
            return None
        ir_image = asanyarray(ir_frame.get_data())

        return ir_image
