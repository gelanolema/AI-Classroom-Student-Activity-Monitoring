
from pathlib import Path
import zipfile

ROOT = Path(".")
OUTPUT = ROOT / "Classroom_Student_Activity_Monitoring_Final.zip"

FILES = [
    Path("data/processed/yolo_dataset"),
    Path("reports/final_dataset_metadata.csv"),
    Path("reports/dataset_quality_report.md"),
    Path("reports/classroom_system_architecture.md"),
    Path("models/classroom_activity_yolov8n.pt"),
]

with zipfile.ZipFile(OUTPUT, "w", zipfile.ZIP_DEFLATED) as z:
    for item in FILES:
        if item.is_file():
            z.write(item, item.as_posix())
            print("Added:", item)
        elif item.is_dir():
            for file in item.rglob("*"):
                if file.is_file() and file.name != "labels.cache":
                    z.write(file, file.as_posix())
            print("Added folder:", item)
        else:
            print("WARNING - Not found:", item)

print("\nFINAL ZIP PACKAGE CREATED")
print("File:", OUTPUT)
print("Size (MB):", round(OUTPUT.stat().st_size / (1024 * 1024), 2))
