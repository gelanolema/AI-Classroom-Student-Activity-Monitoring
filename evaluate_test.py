
from ultralytics import YOLO

# Load the best trained model
model = YOLO(
    "runs/detect/runs/classroom_monitoring/yolov8n_baseline/weights/best.pt"
)

print("Evaluating model on TEST dataset...")

# Evaluate using the separate test split
results = model.val(
    data="data/processed/yolo_dataset/data.yaml",
    split="test",
    imgsz=416,
    batch=4,
    device="cpu",
    workers=0,
    plots=True,
    project="runs/classroom_monitoring",
    name="test_evaluation"
)

print("TEST evaluation completed!")
print("Precision:", results.box.mp)
print("Recall:", results.box.mr)
print("mAP50:", results.box.map50)
print("mAP50-95:", results.box.map)
