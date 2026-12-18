# Custom Piper Dataset

## 1. Dataset Overview

A custom robotic manipulation dataset was prepared for the AgileX Piper + OpenVLA project.

The dataset is stored in RLDS (Robot Learning Dataset Specification) format and is used for fine-tuning the OpenVLA model.

## 2. Dataset Information

| Parameter | Value |
|---|---|
| Robot | AgileX Piper |
| Dataset Format | RLDS |
| Number of Trajectories | 200 |
| Number of Transitions | 37,759 |
| Number of Shards | 32 |
| Dataset Key | piper_dataset |
| Dataset Size | Approximately 2.3 GB |

## 3. Joint Information

The dataset contains:

- Joint position information for six robotic joints.
- Six joint action values.
- Gripper position and action information.
- Robot state and action data.

## 4. Dataset Structure

The dataset contains visual observations, robot states, actions and task instructions.

## 5. Action Representation

The action space contains seven values:

- Joint 1
- Joint 2
- Joint 3
- Joint 4
- Joint 5
- Joint 6
- Gripper

The gripper action is normalized during dataset processing.

## 6. Dataset Usage

The custom Piper dataset was used to fine-tune OpenVLA using LoRA.

## 7. Files to Be Added

- Joint position values
- Joint action values
- Gripper values
- Dataset statistics
- Sample images
- Complete RLDS dataset

The complete dataset will be hosted separately because of its size.
