# Project Results

## OpenVLA Fine-Tuning
- Fine-tuning completed successfully.
- Training steps: 4620.
- LoRA adapter merged with the pretrained OpenVLA model.

## Model Output
- Input: Camera image and natural-language instruction.
- Output: 7 action values.
- 6 joint action values.
- 1 gripper action value.

## API Testing
- API server started successfully.
- Port: 8000.
- API documentation endpoint: `/docs`.
- Action endpoint: `/act`.
- Test request returned 7 finite action values.

## Dataset
- Trajectories: 200.
- Transitions: 37,759.
- Format: RLDS.

## Hardware Status
Physical Piper pick-and-place execution has not yet been confirmed.
