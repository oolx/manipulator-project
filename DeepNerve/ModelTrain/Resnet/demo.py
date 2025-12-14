import torch.nn as nn
import torch.optim as optim
from dataloader import data_load
from utils.torch_utils import select_device
import torch


class Net(nn.Module):
    """自定义卷积神经网络类"""

    def __init__(self):
        super(Net, self).__init__()
        self.conv1 = nn.Conv2d(1, 32, 3)
        self.pool1 = nn.MaxPool2d(2, 2)
        self.conv2 = nn.Conv2d(32, 64, 3)
        self.pool2 = nn.MaxPool2d(2, 2)
        self.conv3 = nn.Conv2d(64, 128, 3)
        self.pool3 = nn.MaxPool2d(2, 2)
        self.fc4 = nn.Linear(128 * 12 * 12, 1024)
        self.fc5 = nn.Linear(1024, 136)
        self.dropout = nn.Dropout(p=0.2)

    def forward(self, x):
        x = self.pool1(nn.functional.relu(self.conv1(x)))
        x = self.pool2(nn.functional.relu(self.conv2(x)))
        x = self.pool3(nn.functional.relu(self.conv3(x)))
        x = x.view(x.size(0), -1)
        x = nn.functional.relu(self.fc4(x))
        x = self.dropout(x)
        x = self.fc5(x)

        return x


if __name__ == "__main__":
    csv_file = r'F:\information\DeepNerve\Dataset\Resnet\FACE\P1_Facial_Keypoints\test_frames_keypoints.csv'
    root_dir = r'F:\information\DeepNerve\Dataset\Resnet\FACE\P1_Facial_Keypoints\test'
    # define the data tranform

    training_dataset = data_load(csv_file, root_dir, output_size=(640, 640), batch_size=4)

    # 实例化网络、损失函数和优化器
    net = Net()

    # 检测GPU可用性，如果可用就使用GPU，否则使用CPU
    device = '0' if torch.cuda.is_available() else 'cpu'
    device = select_device(device)

    # 将模型放到设备上进行训练
    net.to(device)

    criterion = nn.MSELoss()
    optimizer = optim.Adam(net.parameters(), lr=0.001)

    net.train()
    for epoch in range(10):
        running_loss = 0.0
        # 迭代训练集中的所有batch
        for batch_i, data in enumerate(training_dataset):
            inputs = data['image']
            labels = data['keypoints']

            labels = labels.view(labels.size(0), -1)

            # 将变量转换为浮点数以进行回归损失计算
            inputs = inputs.type(torch.FloatTensor)
            labels = labels.type(torch.FloatTensor)

            # 将图像和关键点数据移动到指定设备上进行训练
            inputs = inputs.to(device)
            labels = labels.to(device)

            optimizer.zero_grad()

            output_pts = net(inputs)

            loss = criterion(output_pts, labels)
            loss.backward()

            optimizer.step()

            running_loss += loss.item()
            # 每10个batch输出一次loss和进度
            if batch_i % 10 == 9:
                print('Epoch: {}, Batch: {}, Avg. Loss: {}'.format(epoch + 1, batch_i + 1, running_loss / 10))
                running_loss = 0.0
    print('Finished Training')

    ## TODO: 更改模型名称以使其在每个新模型中独特
    model_dir = 'weights/'
    model_name = 'model.pt'

    # 训练结束后，在'saved_models'目录下保存模型参数
    torch.save(net.state_dict(), model_dir + model_name)

