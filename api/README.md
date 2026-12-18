# OpenVLA API Deployment

This folder contains the API implementation used to communicate with the fine-tuned OpenVLA model.

## Technologies

- Python
- FastAPI
- Uvicorn
- PyTorch
- OpenVLA

## API Functionality

The API provides an endpoint for receiving:

- Camera images
- Natural-language task instructions

The `/act` endpoint processes the inputs using the fine-tuned OpenVLA model and returns a seven-dimensional action prediction.

## Deployment

The OpenVLA model was deployed on the college GPU server using FastAPI.

The API was tested successfully.

Actual API source code and deployment instructions will be added here.
