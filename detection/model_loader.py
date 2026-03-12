from ultralytics import YOLO

def load_yolo_model(model_path="yolov8n.pt"):
    """
    Loads the YOLOv8n model optimized for CPU inference.
    """
    model = YOLO(model_path)
    # We load explicitly to CPU if we want, but YOLO handles this.
    # It will automatically download 'yolov8n.pt' if missing.
    return model
