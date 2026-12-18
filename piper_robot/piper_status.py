"""
AgileX Piper Robot Status Monitor
OpenVLA Project

Read-only diagnostic script.
Does not send movement commands.
"""

import time
from piper_sdk import C_PiperInterface_V3


def main():

    print("Connecting to AgileX Piper...")

    piper = C_PiperInterface_V3("can0")

    print("Piper interface initialized.")

    try:
        while True:

            status = piper.GetArmStatus()

            print("\n========== PIPER STATUS ==========")

            print("Control Mode:", status.ctrl_mode)
            print("Teach Status:", status.teach_status)
            print("Arm Status:", status.arm_status)
            print("Error Code:", status.err_code)

            print("==================================")

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nStatus monitoring stopped.")


if __name__ == "__main__":
    main()
