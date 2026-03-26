import cv2
import numpy as np
from PIL import Image
import torch

def preprocess_image(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    img = cv2.resize(img, (128, 128))
    img = img / 255.0
    img = np.expand_dims(img, axis=[0, 1])
    return torch.tensor(img, dtype=torch.float32)

def postprocess_image(tensor):
    img = tensor.squeeze().detach().numpy()
    img = (img * 255).astype(np.uint8)
    return img