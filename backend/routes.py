import cv2
from fastapi import APIRouter, File, UploadFile, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from detection.detect import SimplePedestrianDetector

router = APIRouter()
templates = Jinja2Templates(directory="frontend/templates")

detector = SimplePedestrianDetector(confidence_threshold=0.4)

@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.get("/health")
async def health_check():
    return {"status": "ok"}

def generate_frames(source=0):
    cap = cv2.VideoCapture(source)
    
    # Check if this is a webcam
    if source == 0:
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break
            
        processed_frame, alert, count, fps = detector.process(frame)
        
        # Encode
        ret, buffer = cv2.imencode('.jpg', processed_frame)
        frame_bytes = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
               
    cap.release()

@router.get("/video_feed")
async def video_feed():
    return StreamingResponse(generate_frames(0), media_type="multipart/x-mixed-replace; boundary=frame")

@router.post("/detect-image")
async def detect_image(file: UploadFile = File(...)):
    # Create temp path
    temp_path = f"uploads/{file.filename}"
    with open(temp_path, "wb") as buffer:
        buffer.write(await file.read())
        
    frame = cv2.imread(temp_path)
    processed_frame, alert, count, _ = detector.process(frame)
    # Re-draw without HUD for raw image? Optional.
    
    output_path = f"outputs/detected_{file.filename}"
    cv2.imwrite(output_path, processed_frame)
    
    # Return dummy stream or success
    return {"filename": file.filename, "detections": count, "alert": alert}

@router.post("/detect-video")
async def detect_video(file: UploadFile = File(...)):
    # Very basic placeholder for video upload process
    temp_path = f"uploads/{file.filename}"
    with open(temp_path, "wb") as buffer:
        buffer.write(await file.read())
    return {"status": "Video Uploaded. Ready for processing via Stream API"}
