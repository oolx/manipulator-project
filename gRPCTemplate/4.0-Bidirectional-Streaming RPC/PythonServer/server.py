from concurrent import futures  # 导入并发模块
import grpc  # 导入gRPC模块用于实现分布式通信
from grpc_reflection.v1alpha import reflection
import protobuf_pb2  # 导入自定义protobuf文件中生成的协议缓冲区
import protobuf_pb2_grpc  # 导入自定义protobuf文件中生成的gRPC服务接口定义

from application import ServerApplication

if __name__ == '__main__':
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))  # 创建gRPC服务器对象

    protobuf_pb2_grpc.add_BidirectionalStreamingRPCServicer_to_server(ServerApplication(), server)  # 添加类到gRPC服务器

    SERVICE_NAMES = (  # 定义需要提供给客户端的服务名列表，包括服务类名和Reflection
        protobuf_pb2.DESCRIPTOR.services_by_name['BidirectionalStreamingRPC'].full_name,
        reflection.SERVICE_NAME
    )

    reflection.enable_server_reflection(SERVICE_NAMES, server)

    server.add_insecure_port('[::]:50051')  # 监听本地50051端口
    server.start()  # 启动gRPC服务器
    server.wait_for_termination()  # 阻塞主线程，等待gRPC服务器关闭
