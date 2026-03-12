from ultralytics import YOLO

def train_model():
    # Load YOLOv8n base model
    model = YOLO("yolov8n.yaml").load("yolov8n.pt")
    
    # Train the model with small batch size and early stopping
    model.train(
        data="config.yaml",
        epochs=10, 
        batch=16,
        imgsz=640,
        patience=3, # Early stopping
        project="runs/detect",
        name="pedestrian_guard"
    )

if __name__ == "__main__":
    train_model()
