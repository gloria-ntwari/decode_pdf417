import cv2
from pyzbar.pyzbar import decode
from PIL import Image

# Path to your image
image_path = "da95d779-dbf4-48b9-b70d-e96a1d90644f.png"

# Read image using OpenCV
img = cv2.imread(image_path)

# Decode the PDF417 barcode
decoded_objects = decode(img)

# Print decoded information
if decoded_objects:
    for obj in decoded_objects:
        print("Type:", obj.type)
        print("Data:", obj.data.decode("utf-8"))
else:
    print("No barcode detected.")
