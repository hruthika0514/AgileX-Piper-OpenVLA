import cv2
import os
from datetime import datetime

# IP Webcam URL from your Android phone
IP_WEBCAM_URL = "http://192.168.1.100:8080/video"

# Folder to save captured images
SAVE_DIR = "camera_images"
os.makedirs(SAVE_DIR, exist_ok=True)

# Connect to phone camera
camera = cv2.VideoCapture(IP_WEBCAM_URL)

if not camera.isOpened():
    print("Error: Could not connect to IP Webcam.")
    print("Check that both devices are on the same Wi-Fi.")
    exit()

print("Connected to IP Webcam.")
print("Press SPACE to capture an image.")
print("Press Q to quit.")

while True:
    ret, frame = camera.read()

    if not ret:
        print("Unable to receive camera frame.")
        break

    cv2.imshow("Piper - IP Webcam", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord(' '):
        filename = datetime.now().strftime("piper_%Y%m%d_%H%M%S.jpg")
        filepath = os.path.join(SAVE_DIR, filename)
        cv2.imwrite(filepath, frame)
        print("Image saved:", filepath)

    elif key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

