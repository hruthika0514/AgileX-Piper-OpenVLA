# AgileX Piper + OpenVLA
### Vision-Language-Action Based Robotic Pick and Place Using AgileX Piper

## 1. Project Overview

This project focuses on developing a vision-language-action (VLA) based robotic manipulation system using the AgileX Piper robotic arm and OpenVLA.

The system aims to understand natural-language instructions and visual information from a camera to perform robotic pick-and-place tasks.

## 2. Project Objectives

- Integrate OpenVLA with the AgileX Piper robotic arm.
- Use camera images as visual input.
- Understand natural-language manipulation instructions.
- Prepare and process a robotic demonstration dataset.
- Fine-tune OpenVLA using the prepared Piper dataset.
- Deploy the fine-tuned model through an API.
- Generate robotic actions for pick-and-place tasks.

## 3. System Architecture

The proposed system follows this workflow:

1. Camera captures the environment.
2. User provides a natural-language instruction.
3. Image and instruction are sent to OpenVLA.
4. Fine-tuned OpenVLA predicts robotic actions.
5. The predicted actions are processed by the deployment interface.
6. AgileX Piper executes the corresponding movements.

## 4. Technologies Used

- Python
- OpenVLA
- PyTorch
- Hugging Face
- LoRA Fine-Tuning
- TensorFlow Datasets / RLDS
- AgileX Piper Robotic Arm
- Piper SDK
- CAN Communication
- FastAPI
- MATLAB (simulation and supporting work, where applicable)

## 5. Dataset

A custom Piper dataset was prepared in RLDS format.

Dataset information:

- Number of trajectories: 200
- Number of transitions: 37,759
- Dataset format: RLDS
- Dataset key: `piper_dataset`
- Robot state: Joint positions
- Action representation: Six joint actions and one gripper action.

The dataset is used for fine-tuning the OpenVLA model.

## 6. Model Fine-Tuning

OpenVLA was fine-tuned using the prepared Piper dataset.

Fine-tuning configuration:

- Method: LoRA
- LoRA rank: 32
- LoRA alpha: 16
- Learning rate: 0.0005
- Training steps: 4,620

The fine-tuned model was merged and tested through the deployment API.

## 7. Deployment

An API-based deployment interface was configured using FastAPI.

The `/act` endpoint accepts an image and a natural-language instruction and returns a seven-dimensional action prediction.

The API was tested successfully.

Physical robot execution and complete pick-and-place validation remain ongoing.

## 8. Repository Structure

```text
AgileX-Piper-OpenVLA/
│
├── README.md
├── documentation/
├── dataset/
├── matlab/
├── openvla/
│   ├── training/
│   ├── fine_tuning/
│   ├── model_merging/
│   └── deployment/
├── piper_robot/
│   ├── robot_control/
│   ├── joint_control/
│   ├── gripper_control/
│   └── can_configuration/
├── api/
├── results/
│   ├── screenshots/
│   ├── graphs/
│   └── videos/
├── requirements.txt
└── .gitignore
```

## 9. Project Results

- Custom Piper RLDS dataset prepared.
- OpenVLA fine-tuning completed.
- Fine-tuned model successfully merged.
- API deployment configured.
- Seven-dimensional action prediction tested.
- Physical robot integration and demonstration are in progress.

## 10. Future Work

- Complete Piper run-mode configuration.
- Establish reliable CAN-based robot control.
- Integrate real-time camera input.
- Connect OpenVLA predictions to the physical robot.
- Demonstrate complete pick-and-place execution.

## 11. Acknowledgements

We acknowledge the developers of OpenVLA and AgileX Robotics for their software, documentation, and robotic hardware.

---

**Project:** Vision-Language-Action Based Robotic Pick and Place Using AgileX Piper
