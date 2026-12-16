
from pathlib import Path
from collections import defaultdict
import random
import shutil
import csv

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "processed" / "unified_clean"
OUTPUT = ROOT / "data" / "processed" / "yolo_dataset"

CLASSES = {
    0: "Attending",
    1: "Looking_Back",
    2: "Side_Talking",
    3: "Using_Mobile_Phone",
    4: "Sleeping"
}

RATIOS = {
    "train": 0.70,
    "val": 0.20,
    "test": 0.10
}

random.seed(42)

images_dir = SOURCE / "images"
labels_dir = SOURCE / "labels"

# Read all images and their class labels
samples = []

for image_path in images_dir.iterdir():

    if not image_path.is_file():
        continue

    label_path = labels_dir / (image_path.stem + ".txt")

    if not label_path.exists():
        continue

    class_ids = set()

    for line in label_path.read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) == 5:
            class_ids.add(int(parts[0]))

    samples.append({
        "image": image_path,
        "label": label_path,
        "classes": class_ids
    })

# Randomize and split whole images
random.shuffle(samples)

total = len(samples)
train_end = int(total * RATIOS["train"])
val_end = train_end + int(total * RATIOS["val"])

splits = {
    "train": samples[:train_end],
    "val": samples[train_end:val_end],
    "test": samples[val_end:]
}

# Create folders and copy images and labels
for split_name, split_samples in splits.items():

    image_out = OUTPUT / split_name / "images"
    label_out = OUTPUT / split_name / "labels"

    image_out.mkdir(parents=True, exist_ok=True)
    label_out.mkdir(parents=True, exist_ok=True)

    for item in split_samples:
        shutil.copy2(item["image"], image_out / item["image"].name)
        shutil.copy2(item["label"], label_out / item["label"].name)

# Create split manifest
manifest_path = OUTPUT / "split_manifest.csv"

with open(manifest_path, "w", newline="", encoding="utf-8-sig") as f:

    writer = csv.writer(f)
    writer.writerow(["image_filename", "split", "activity_classes"])

    for split_name, split_samples in splits.items():
        for item in split_samples:
            names = [
                CLASSES[c]
                for c in sorted(item["classes"])
                if c in CLASSES
            ]

            writer.writerow([
                item["image"].name,
                split_name,
                "; ".join(names)
            ])

# Print distribution
print("\n===== DATASET SPLIT REPORT =====")

for split_name, split_samples in splits.items():

    print(f"\n{split_name.upper()}: {len(split_samples)} images")

    counts = defaultdict(int)

    for item in split_samples:
        for cid in item["classes"]:
            counts[cid] += 1

    for cid, name in CLASSES.items():
        print(f"{name}: {counts[cid]} images")

print("\nTOTAL IMAGES:", total)
print("Manifest:", manifest_path)
print("Output:", OUTPUT)
print("\nDataset splitting completed.")
