from torchvision import transforms
from dataloader import Rescale, RandomCrop, Normalize, ToTensor, DatasetLoader

if __name__ == "__main__":
    csv_file = r'F:\information\DeepNerve\Dataset\Resnet\FACE\P1_Facial_Keypoints\test_frames_keypoints.csv'
    root_dir = r'F:\information\DeepNerve\Dataset\Resnet\FACE\P1_Facial_Keypoints\test'
    # define the data tranform
    # order matters! i.e. rescaling should come before a smaller crop
    data_transform = transforms.Compose([Rescale((640, 400)),
                                         Normalize(),
                                         ToTensor()])

    # create the transformed dataset
    transformed_dataset = DatasetLoader(csv_file, root_dir, transform=data_transform)

    # print some stats about the transformed data
    print('Number of images: ', len(transformed_dataset))

    # make sure the sample tensors are the expected size
    for i in range(5):
        sample = transformed_dataset[i]
        print(i, sample['image'].size(), sample['keypoints'].size())