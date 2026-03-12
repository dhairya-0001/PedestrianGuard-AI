import cv2
import time

def calculate_fps(prev_time):
    current_time = time.time()
    fps = 1 / (current_time - prev_time) if (current_time - prev_time) > 0 else 0
    return fps, current_time

def check_proximity_alert(box_height, frame_height, threshold_ratio=0.5):
    """
    If the bounding box height is greater than a certain percentage of the frame height,
    consider the pedestrian too close.
    """
    return (box_height / frame_height) > threshold_ratio

def draw_detections(frame, bbox, conf, is_close):
    x1, y1, x2, y2 = bbox
    color = (0, 0, 255) if is_close else (0, 255, 0) # Red if close, Green if safe
    label = f"Pedestrian: {conf:.2f}"
    
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
    cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
