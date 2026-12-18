"""
AgileX Piper Gripper Position Monitor
Read-only diagnostic script.
Does not operate the gripper.
"""

import time
from piper_sdk import C_PiperInterface_V3


def main():

    print("Connecting to AgileX Piper...")

    piper = C_PiperInterface_V3("can0")

    print("Reading gripper information...")

    try:
        while True:

            gripper_data = piper.GetArmGripperMsgs()

            print("\n========== GRIPPER STATUS ==========")
            print(gripper_data)
            print("====================================")

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nGripper monitoring stopped.")


if __name__ == "__main__":
    main()
