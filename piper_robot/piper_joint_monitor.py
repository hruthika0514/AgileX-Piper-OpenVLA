"""
AgileX Piper Joint Position Monitor
Read-only monitoring script.
Does not move the robot.
"""

import time
from piper_sdk import C_PiperInterface_V3


def main():

    print("Connecting to Piper through can0...")

    piper = C_PiperInterface_V3("can0")

    print("Reading joint positions...")

    try:
        while True:

            joint_data = piper.GetArmJointMsgs().joint_state

            print("\n========== JOINT POSITIONS ==========")

            print("Joint 1:", joint_data.joint_1)
            print("Joint 2:", joint_data.joint_2)
            print("Joint 3:", joint_data.joint_3)
            print("Joint 4:", joint_data.joint_4)
            print("Joint 5:", joint_data.joint_5)
            print("Joint 6:", joint_data.joint_6)

            print("=====================================")

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


if __name__ == "__main__":
    main()
