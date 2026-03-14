'''import cv2
image = cv2.imread("phase1/python_image.prg")
if image is None :
    print("error:image not found")
else:
    print("image loaded successfully")'''
import cv2

print("OpenCV installed successfully")
import cv2

image = cv2.imread("image.png")

if image is None:
    print("Error: Image not found")
else:
    print("Image loaded successfully")