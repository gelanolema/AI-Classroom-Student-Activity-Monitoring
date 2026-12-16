
from ultralytics import YOLO
import torch

print("PyTorch version:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
print("Starting YOLOv8n training...")

# Load a small pretrained YOLO model
model = YOLO("yolov8n.pt")

# Train the classroom activity detection model
results = model.train(
    data="data/processed/yolo_dataset/data.yaml",
    epochs=5,
    imgsz=416,
    batch=4,
    device="cpu",
    workers=0,
    project="runs/classroom_monitoring",
    name="yolov8n_baseline",
    patience=5,
    plots=True
)

print("Training completed successfully!")
