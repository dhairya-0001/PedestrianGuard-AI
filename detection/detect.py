import cv2
import time
import torch
from detection.model_loader import load_yolo_model
from detection.utils import calculate_fps, draw_detections, check_proximity_alert

class SimplePedestrianDetector:
    def __init__(self, confidence_threshold=0.5):
        self.model = load_yolo_model()
        self.confidence_threshold = confidence_threshold
        self.process_every_n_frames = 2
        self.frame_count = 0
        self.prev_time = time.time()
        self.last_boxes = []

    def process(self, frame):
        self.frame_count += 1
        fps, self.prev_time = calculate_fps(self.prev_time)
        
        # Frame skipping logic
        if self.frame_count % self.process_every_n_frames == 1 or not hasattr(self, 'last_boxes'):
            with torch.no_grad():
                # classes=[0] ensures we only detect people
                results = self.model.predict(frame, classes=[0], conf=self.confidence_threshold, verbose=False)
            self.last_boxes = results[0].boxes
        
        boxes = self.last_boxes
        
        alert_triggered = False
        detections_count = 0
        
        if boxes is not None:
            for box in boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                
                # Proximity check based on bounding box height
                box_height = y2 - y1
                frame_height = frame.shape[0]
                is_close = check_proximity_alert(box_height, frame_height)
                
                if is_close:
                    alert_triggered = True
                
                draw_detections(frame, (x1, y1, x2, y2), conf, is_close)
                detections_count += 1
                
        # Draw HUD info
        cv2.putText(frame, f"FPS: {fps:.1f}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Detections: {detections_count}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        if alert_triggered:
            cv2.rectangle(frame, (0, 0), (frame.shape[1], frame.shape[0]), (0, 0, 255), 10) # Warning border
            cv2.putText(frame, "WARNING: PEDESTRIAN TOO CLOSE", (frame.shape[1]//2 - 250, 120), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

        return frame, alert_triggered, detections_count, fps
