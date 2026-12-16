from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "data" / "processed"

classes = [
    "Attending",
    "Looking_Back",
    "Side_Talking",
    "Using_Mobile_Phone",
    "Sleeping"
]

total_images = 0
total_labels = 0
total_metadata = 0

print("\n===== PROCESSED DATASET INTEGRITY AUDIT =====")

for class_name in classes:
    folder = BASE / class_name
    image_dir = folder / "images"
    label_dir = folder / "labels"
    csv_file = folder / f"{class_name}_metadata.csv"

    images = list(image_dir.glob("*")) if image_dir.exists() else []
    images = [p for p in images if p.is_file()]

    labels = list(label_dir.glob("*.txt")) if label_dir.exists() else []

    image_stems = {p.stem for p in images}
    label_stems = {p.stem for p in labels}

    missing_labels = image_stems - label_stems
    labels_without_images = label_stems - image_stems

    metadata_rows = 0
    if csv_file.exists():
        df = pd.read_csv(csv_file)
        metadata_rows = len(df)

    total_images += len(images)
    total_labels += len(labels)
    total_metadata += metadata_rows

    print(f"\n{class_name}")
    print("Images:", len(images))
    print("Labels:", len(labels))
    print("Metadata rows:", metadata_rows)
    print("Images without labels:", len(missing_labels))
    print("Labels without images:", len(labels_without_images))

    if missing_labels or labels_without_images:
        print("STATUS: CHECK REQUIRED")
    else:
        print("STATUS: Image-label pairing OK")

print("\n===== OVERALL TOTAL =====")
print("Images:", total_images)
print("Labels:", total_labels)
print("Metadata rows:", total_metadata)
print("\nAudit completed.")