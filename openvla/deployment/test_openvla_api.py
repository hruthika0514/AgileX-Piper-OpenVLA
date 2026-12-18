import requests
import json_numpy
import numpy as np
from PIL import Image

# OpenVLA API endpoint
API_URL = "http://localhost:8000/act"

# Camera image
IMAGE_PATH = "piper_camera_view.png"

# Task instruction
INSTRUCTION = "Pick up the red cube and place it inside the white basket."

# Dataset normalization key
UNNORM_KEY = "piper_dataset"


def test_openvla_api():

    print("Loading camera image...")

    image = np.array(
        Image.open(IMAGE_PATH).convert("RGB")
    )

    payload = {
        "image": image,
        "instruction": INSTRUCTION,
        "unnorm_key": UNNORM_KEY
    }

    print("Sending request to OpenVLA...")

    response = requests.post(
        API_URL,
        data=json_numpy.dumps(payload),
        headers={"Content-Type": "application/json"},
        timeout=300
    )

    response.raise_for_status()

    result = json_numpy.loads(response.text)

    print("\n===== OPENVLA PREDICTION =====")
    print(result)

    print("\nAPI test completed successfully.")


if __name__ == "__main__":
    test_openvla_api()
