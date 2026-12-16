
import csv
from pathlib import Path
from collections import Counter
import cv2

ROOT = Path("data/processed/yolo_dataset")
SOURCE_CSV = Path("data/processed/unified/unified_metadata.csv")
OUTPUT_CSV = Path("reports/final_dataset_metadata.csv")

CLASS_NAMES = {
    0: "Attending",
    1: "Looking_Back",
    2: "Side_Talking",
    3: "Using_Mobile_Phone",
    4: "Sleeping"
}

# Load original unified metadata
source_data = {}

with open(SOURCE_CSV, "r", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        source_data[row["image_filename"]] = row

metadata_rows = []

for split in ["train", "val", "test"]:
    image_folder = ROOT / split / "images"
    label_folder = ROOT / split / "labels"

    for image_path in sorted(image_folder.iterdir()):
        if not image_path.is_file():
            continue

        image = cv2.imread(str(image_path))
        if image is None:
            print("Unreadable image:", image_path.name)
            continue

        height, width = image.shape[:2]
        label_path = label_folder / (image_path.stem + ".txt")

        counts = Counter()

        if label_path.exists():
            with open(label_path, "r", encoding="utf-8") as f:
                for line in f:
                    parts = line.strip().split()
                    if len(parts) == 5:
                        try:
                            class_id = int(float(parts[0]))
                            if class_id in CLASS_NAMES:
                                counts[class_id] += 1
                        except ValueError:
                            pass

        activity_classes = [
            CLASS_NAMES[class_id]
            for class_id in sorted(counts)
        ]

        original = source_data.get(image_path.name, {})
        source_filename = original.get("source_filenames", "unknown")
        source_dataset = (
            source_filename.split("__")[0]
            if "__" in source_filename else "unknown"
        )

        row = {
            "filename": image_path.name,
            "split": split,
            "activity_classes": "; ".join(activity_classes),
            "number_of_visible_students": "not_assessed",
           "number_of_target_annotations": sum(counts.values()),
            "image_width": width,
            "image_height": height,
            "image_format": image_path.suffix.replace(".", "").upper(),
            "source_dataset": source_dataset,
            "source_filename": source_filename,
            "source_collection_session": "not_recorded",
            "Attending_annotations": counts[0],
            "Looking_Back_annotations": counts[1],
            "Side_Talking_annotations": counts[2],
            "Using_Mobile_Phone_annotations": counts[3],
            "Sleeping_annotations": counts[4]
        }

        metadata_rows.append(row)

OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_CSV, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=metadata_rows[0].keys()
    )
    writer.writeheader()
    writer.writerows(metadata_rows)

print("FINAL METADATA CREATED")
print("Total metadata rows:", len(metadata_rows))
print("Output:", OUTPUT_CSV)
print("Split counts:", dict(Counter(r["split"] for r in metadata_rows)))
