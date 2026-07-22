from ultralytics import YOLO

# Load model sekali saja
model = YOLO("models/best.pt")

def detect_plate(frame):
    return model(frame, verbose=False)