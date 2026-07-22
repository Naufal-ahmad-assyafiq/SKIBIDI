from ultralytics import YOLO

# Memuat model YOLOv8 nano (pretrained)
model = YOLO("yolov8n.pt")

# Melatih model
model.train(
    data="dataset/data.yaml",
    epochs=50,
    imgsz=640,
    batch=8,
    project="runs",
    name="skibidi_plate"
)