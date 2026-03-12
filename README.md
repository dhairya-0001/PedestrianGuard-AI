<<<<<<< HEAD
# PedestrianGuard AI

## Project Overview
PedestrianGuard AI is a lightweight pedestrian detection system that identifies humans in driving scenes and highlights potential collision risks. The system simulates a safety module used in Advanced Driver Assistance Systems (ADAS) and autonomous vehicles. It operates smoothly on low-end PCs (8GB RAM, CPU only) and offers a modern interactive web interface.

## YOLOv8 Pedestrian Detection
This project uses YOLOv8n (nano version) which is highly optimized for fast inference on CPU environments. We restrict the detection to the "person" class to save compute resources. 

## Dataset Preparation
We utilize a subset of the KITTI dataset, containing driving scenes. Images are preprocessed:
- Filtered to include only scenes with pedestrians.
- Resized to 640x640.
- Normalized.
- Converted into YOLO format.

## Architecture
- **Detection**: Powered by YOLOv8n, using `torch.no_grad()` and `model.eval()` to optimize CPU inference. Frame skipping is implemented for better performance.
- **Backend**: FastAPI manages the web server and streaming routes.
- **Frontend**: A custom HUD-inspired interface serves as the dashboard.

## Optimization Strategies
- **Frame Skipping**: Process every 2nd frame during video streams.
- **Resolution Scaling**: Downscale video frames.
- **CPU Inference**: Optimized models running natively.

## Installation
1. Clone the repository
2. Install dependencies:
   `pip install -r requirements.txt`

## How to Run
Start the FastAPI server:
`uvicorn backend.main:app --reload`
Then open `http://localhost:8000` in your web browser.

## Resume-Ready Project Description
*Developed a real-time Pedestrian Detection System simulating ADAS using YOLOv8 and FastAPI. Optimized for CPU inference using frame skipping and resolution scaling, ensuring smooth operation on low-end hardware. Created a custom automotive HUD interface for real-time risk alerts based on bounding box proximity heuristics.*
=======
# PedestrianGuard-AI
Developed a CPU-optimized pedestrian detection system using YOLOv8 and the KITTI dataset, capable of real-time pedestrian identification with safety alerts through an interactive FastAPI-powered web dashboard.
>>>>>>> b65dfb6b5b5ea77d032f75122fb9b8b8b339487f
