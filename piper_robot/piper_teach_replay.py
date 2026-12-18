"""
AgileX Piper - Teach and Replay

Purpose:
1. Record robot joint positions.
2. Save recorded positions to a JSON file.
3. Load and inspect recorded positions.

This version does NOT command the robot to move.
"""

import json
import time
from datetime import datetime
from piper_sdk import C_PiperInterface_V3


OUTPUT_FILE = "piper_teach_recording.json"
RECORD_DURATION = 10
SAMPLE_INTERVAL = 0.1


def get_joint_positions(piper):

    joint_data = piper.GetArmJointMsgs().joint_state

    return {
        "joint_1": joint_data.joint_1,
        "joint_2": joint_data.joint_2,
        "joint_3": joint_data.joint_3,
        "joint_4": joint_data.joint_4,
        "joint_5": joint_data.joint_5,
        "joint_6": joint_data.joint_6
    }


def record_positions(piper):

    print("Starting joint-position recording...")
    print("Recording duration:", RECORD_DURATION, "seconds")

    recordings = []
    start_time = time.time()

    while time.time() - start_time < RECORD_DURATION:

        positions = get_joint_positions(piper)

        recordings.append({
            "timestamp": time.time(),
            "joint_positions": positions
        })

        time.sleep(SAMPLE_INTERVAL)

    with open(OUTPUT_FILE, "w") as file:
        json.dump(recordings, file, indent=4)

    print("Recording saved:", OUTPUT_FILE)


def replay_preview():

    with open(OUTPUT_FILE, "r") as file:
        recordings = json.load(file)

    print("\nRecorded joint positions:")

    for index, frame in enumerate(recordings):
        print(index + 1, frame["joint_positions"])

    print("\nPreview completed.")
    print("No robot movement commands were sent.")


def main():

    print("Connecting to Piper...")

    piper = C_PiperInterface_V3("can0")

    print("\n1. Record joint positions")
    print("2. Replay recording preview")

    choice = input("Select option: ")

    if choice == "1":
        record_positions(piper)

    elif choice == "2":
        replay_preview()

    else:
        print("Invalid selection.")


if __name__ == "__main__":
    main()
