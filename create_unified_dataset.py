
from pathlib import Path
from collections import defaultdict
import hashlib
import shutil
import csv

ROOT = Path(__file__).resolve().parent
PROCESSED = ROOT / "data" / "processed"
OUTPUT = PROCESSED / "unified"

class_map = {
    "Attending": 0,
    "Looking_Back": 1,
    "Side_Talking": 2,
    "Using_Mobile_Phone": 3,
    "Sleeping": 4
}

# Create output folders
images_out = OUTPUT / "images"
labels_out = OUTPUT / "labels"

images_out.mkdir(parents=True, exist_ok=True)
labels_out.mkdir(parents=True, exist_ok=True)

records = {}

def file_hash(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

for class_name, class_id in class_map.items():

    image_folder = PROCESSED / class_name / "images"
    label_folder = PROCESSED / class_name / "labels"

    for image_path in image_folder.iterdir():

        if not image_path.is_file():
            continue

        label_path = label_folder / (image_path.stem + ".txt")

        if not label_path.exists():
            print("Missing label:", image_path.name)
            continue

        image_hash = file_hash(image_path)

        if image_hash not in records:
            output_name = image_hash[:16] + image_path.suffix.lower()

            records[image_hash] = {
                "image": image_path,
                "output_name": output_name,
                "labels": set(),
                "classes": set(),
                "source_files": set()
            }

        record = records[image_hash]
        record["classes"].add(class_name)
        record["source_files"].add(image_path.name)

        with open(label_path, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()

                if len(parts) != 5:
                    continue

                # Original per-class label ID is 0.
                # Convert it to the unified class ID.
                parts[0] = str(class_id)
                record["labels"].add(" ".join(parts))

# Write unique images, combined labels and metadata
metadata_path = OUTPUT / "unified_metadata.csv"

for record in records.values():

    output_name = record["output_name"]

    shutil.copy2(
        record["image"],
        images_out / output_name
    )

    with open(
        labels_out / (Path(output_name).stem + ".txt"),
        "w",
        encoding="utf-8"
    ) as f:
        for line in sorted(record["labels"]):
            f.write(line + "\n")

with open(metadata_path, "w", newline="", encoding="utf-8-sig") as f:

    writer = csv.writer(f)

    writer.writerow([
        "image_filename",
        "activity_classes",
        "source_filenames",
        "number_of_target_annotations"
    ])

    for record in records.values():
        writer.writerow([
            record["output_name"],
            "; ".join(sorted(record["classes"])),
            "; ".join(sorted(record["source_files"])),
            len(record["labels"])
        ])

print("\n===== UNIFIED DATASET CREATED =====")
print("Unique images:", len(records))
print("Label files:", len(records))
print("Metadata:", metadata_path)
print("Output:", OUTPUT)
print("\nClass IDs:")
for name, class_id in class_map.items():
    print(class_id, "-", name)
