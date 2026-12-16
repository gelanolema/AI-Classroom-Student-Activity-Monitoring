
from ultralytics import YOLO
from pathlib import Path

# Load trained model
model = YOLO("models/classroom_activity_yolov8n.pt")

# Select one image from test dataset
test_folder = Path("data/processed/yolo_dataset/test/images")
images = sorted(test_folder.glob("*"))

if not images:
    print("ERROR: No test images found!")
else:
    image_path = images[0]
    print("Testing image:", image_path)

    # Run prediction
    results = model.predict(
        source=str(image_path),
        imgsz=416,
        conf=0.25,
        device="cpu",
        save=True,
        project="results",
        name="sample_prediction"
    )

    print("Prediction completed!")
    print("Output folder: results/sample_prediction")
