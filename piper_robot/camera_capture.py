"""
AgileX Piper - Camera Capture
Captures images from a USB camera.
"""

import cv2
import os
from datetime import datetime

SAVE_DIR = "camera_images"
CAMERA_INDEX = 0


def main():

    os.makedirs(SAVE_DIR, exist_ok=True)

    camera = cv2.VideoCapture(CAMERA_INDEX)

    if not camera.isOpened():
        print("Error: Camera not detected.")
        return

    print("Camera connected.")
    print("Press SPACE to capture an image.")
    print("Press Q to quit.")

    while True:

        ret, frame = camera.read()

        if not ret:
            print("Unable to read camera.")
            break

        cv2.imshow("Piper Camera", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord(' '):

            filename = datetime.now().strftime(
                "piper_%Y%m%d_%H%M%S.jpg"
            )

            filepath = os.path.join(SAVE_DIR, filename)

            cv2.imwrite(filepath, frame)

            print("Image saved:", filepath)

        elif key == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
