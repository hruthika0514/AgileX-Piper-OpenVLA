# OpenVLA Fine-Tuning – AgileX Piper

## 1. Overview

OpenVLA is a Vision-Language-Action model that combines visual understanding, natural-language instructions and robotic action prediction.

In this project, OpenVLA was fine-tuned using the prepared Piper dataset to adapt the model for robotic manipulation tasks with the AgileX Piper robotic arm.

## 2. Objective

The objective is to enable the model to understand camera images and natural-language instructions and generate corresponding robotic actions.

Example instruction:

"Pick up the red cube and place it inside the white basket."

## 3. Fine-Tuning Environment

| Parameter | Configuration |
|---|---|
| Model | OpenVLA |
| Robot | AgileX Piper |
| Dataset | piper_dataset |
| Framework | PyTorch |
| Training method | LoRA |
| GPU | NVIDIA RTX 6000 Ada |
| Training platform | College GPU server |

## 4. Fine-Tuning Configuration

| Parameter | Value |
|---|---|
| LoRA rank | 32 |
| LoRA alpha | 16 |
| LoRA dropout | 0.0 |
| Learning rate | 0.0005 |
| Batch size | 1 |
| Gradient accumulation | 8 |
| Maximum training steps | 4620 |
| Save steps | 500 |
| Image augmentation | Enabled |

## 5. Training Process

The fine-tuning process involved:

1. Loading the pretrained OpenVLA model.
2. Loading the Piper RLDS dataset.
3. Preparing image, state and action observations.
4. Configuring LoRA for parameter-efficient fine-tuning.
5. Training the model using the Piper dataset.
6. Saving the trained adapter.
7. Merging the adapter with the pretrained model.

## 6. Training Result

The fine-tuning process was completed successfully for 4620 training steps.

The trained LoRA adapter was merged with the pretrained model to produce the final merged OpenVLA model.

## 7. Model Output

The fine-tuned model is designed to generate seven action values:

- Six robot joint action values.
- One gripper action value.

These values are intended for the AgileX Piper robotic arm.

## 8. Model Storage

The merged model is approximately 15 GB.

Due to its size, the complete model will be hosted separately on Hugging Face.

**Hugging Face Model Link:** To be added.

## 9. Important Note

Successful fine-tuning and API inference do not by themselves confirm successful physical robot execution. Physical robot integration and validation are separate stages of the project.

