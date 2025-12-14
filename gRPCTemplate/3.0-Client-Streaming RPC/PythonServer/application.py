import protobuf_pb2  # 导入自定义protobuf文件中生成的协议缓冲区
import protobuf_pb2_grpc  # 导入自定义protobuf文件中生成的gRPC服务接口定义


class ServerApplication(protobuf_pb2_grpc.ClientStreamingRPCServicer):
    def __init__(self):
        pass

    def Test(self, request_iterator, context):
        content_list = list()

        for request in request_iterator:

            content_list.append(request.request)

        response = protobuf_pb2.Reply(reply='{}'.format(",".join(content_list)))

        return response
