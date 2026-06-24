import cv2

def load_image(path):
    img = cv2.imread(path)
    if img is None:
        print("Error: Image not found")
    return img

def save_image(path, img):
    cv2.imwrite(path, img)

def resize_image(img, scale):
    width = int(img.shape[1] * scale / 100)
    height = int(img.shape[0] * scale / 100)
    return cv2.resize(img, (width, height))