# OpenVLA API

## Overview
This folder contains the API deployment and testing details for the fine-tuned OpenVLA model.

## API Framework
- FastAPI
- Uvicorn
- OpenVLA deployment script

## API Server
The OpenVLA model was hosted on the college GPU server using port 8000.

## Endpoints

### GET /docs
Provides the interactive API documentation.

### POST /act
Accepts:
- Camera image
- Natural-language instruction
- Dataset normalization key

Returns:
- 7 action values
- 6 joint action values
- 1 gripper action value

## Example Task
"Pick up the red cube and place it inside the white basket."

## Validation
The API was tested successfully. It returned seven finite action values.

**Note:** Successful API inference does not confirm physical robot execution.
