import pandas as pd
from matplotlib import pyplot as plt
import matplotlib.image as mpimg
import os


def show_keypoints(image, key_pts):
    """Show image with keypoints"""
    plt.imshow(image)
    plt.scatter(key_pts[:, 0], key_pts[:, 1], s=20, marker='.', c='m')


if __name__ == "__main__":
    csv_file = r'C:\Users\Administrator\Desktop\Resnet\P1_Facial_Keypoints\training_frames_keypoints.csv'
    root_dir = r'C:\Users\Administrator\Desktop\Resnet\P1_Facial_Keypoints\training'
    key_pts_frame = pd.read_csv(csv_file)

    n = 0
    image_name = key_pts_frame.iloc[n, 0]
    key_pts = key_pts_frame.iloc[n, 1:].values
    key_pts = key_pts.astype('float').reshape(-1, 2)

    print('Image name: ', image_name)
    print('Landmarks shape: ', key_pts.shape)
    print('First 4 key pts: \n{}'.format(key_pts[:4]))

    # print out some stats about the data
    print('Number of images: ', key_pts_frame.shape[0])

    plt.figure(figsize=(5, 5))
    show_keypoints(mpimg.imread(os.path.join(root_dir, image_name)), key_pts)
    plt.show()
