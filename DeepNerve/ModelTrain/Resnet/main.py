from utils.torch_utils import select_device
from dataloader import data_load
import torch.optim as optim
from torch.nn import MSELoss

import resnet
import torch

if __name__ == "__main__":
    # 加载数据集
    csv_file = r'F:\information\DeepNerve\Dataset\Resnet\FACE\P1_Facial_Keypoints\test_frames_keypoints.csv'
    root_dir = r'F:\information\DeepNerve\Dataset\Resnet\FACE\P1_Facial_Keypoints\test'
    training_dataset = data_load(csv_file, root_dir, output_size=(640, 640), batch_size=4)

    # 创建resnet10模型
    model = resnet.resnet10(sample_size=640, sample_duration=4, shortcut_type='B', num_classes=136, last_fc=True)

    # 检测GPU可用性，如果可用就使用GPU，否则使用CPU
    device = '0' if torch.cuda.is_available() else 'cpu'
    device = select_device(device)
    # 将模型放到设备上进行训练
    model.to(device)
    criterion = MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    num_epochs = 10
    # 开始训练
    train_losses = []
    val_losses = []
    for epoch in range(num_epochs):
        # 训练模型
        model.train()
        train_loss = 0.0
        # 对训练数据进行批量处理
        for batch_i, data in enumerate(training_dataset):
            optimizer.zero_grad()

            # 获取输入图像和相应的关键点标签
            inputs = data['image']
            # 将变量转换为浮点数以进行回归损失计算
            inputs = inputs.type(torch.FloatTensor)
            # 将图像和关键点数据移动到指定设备上进行训练
            inputs = inputs.to(device)
            outputs = model(inputs)
            print(outputs.shape)

            labels = data['keypoints']
            labels = labels.type(torch.FloatTensor)
            labels = labels.to(device)
            labels = labels.view(labels.size(0), -1)
            print(labels.shape)

            loss = criterion(outputs, labels)

            loss.backward()

            optimizer.step()

            train_loss += loss.item() * inputs.size(0)

        train_loss /= len(training_dataset)
        train_losses.append(train_loss)

    ## TODO: 更改模型名称以使其在每个新模型中独特
    model_dir = 'weights/'
    model_name = 'model.pt'

    # 训练结束后，在'saved_models'目录下保存模型参数
    torch.save(model.state_dict(), model_dir + model_name)
