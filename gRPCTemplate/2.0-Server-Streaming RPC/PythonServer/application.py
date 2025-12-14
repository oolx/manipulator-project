import protobuf_pb2  # 导入自定义protobuf文件中生成的协议缓冲区
import protobuf_pb2_grpc  # 导入自定义protobuf文件中生成的gRPC服务接口定义


class ServerApplication(protobuf_pb2_grpc.ServerStreamingRPCServicer):
    def __init__(self):
        self.flag = False

    def Test(self, request, context):
        content = request.request
        if content == 'start':
            self.flag = True
            while self.flag:
                response = protobuf_pb2.Reply(reply='{data}')
                yield response
        if content == 'stop':
            self.flag = False
