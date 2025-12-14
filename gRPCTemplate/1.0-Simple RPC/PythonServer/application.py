import protobuf_pb2  # 导入自定义protobuf文件中生成的协议缓冲区
import protobuf_pb2_grpc  # 导入自定义protobuf文件中生成的gRPC服务接口定义


class ServerApplication(protobuf_pb2_grpc.SimpleRPCServicer):
    def __init__(self):
        pass

    def Test(self, request, context):
        content = request.request
        return protobuf_pb2.Reply(reply=content)
