
from pathlib import Path
import shutil
import csv
import cv2

root = Path("data/raw/student_behavior_dataset")
image_dir = root / "train" / "images"
label_dir = root / "train" / "labels"

output = Path("data/processed/Side_Talking")
out_images = output / "images"
out_labels = output / "labels"

out_images.mkdir(parents=True, exist_ok=True)
out_labels.mkdir(parents=True, exist_ok=True)

# Original YOLO class IDs
TALKING_ID = 3
DISCUSS_ID = 6

# Two additional Discuss candidates selected from the contact sheet
discuss_candidates = {
    "110_001944_jpg.rf.ff77db0a9b77aee34fe2e5a4fb9307a0",
    "3005165_jpg.rf.4c73bd560ca76180962697771aa82da6"
}

selected = {}

# Select all images labelled Talking each other
for label_file in label_dir.glob("*.txt"):
    lines = label_file.read_text(encoding="utf-8").splitlines()

    if any(line.strip() and int(line.split()[0]) == TALKING_ID
           for line in lines):
        selected[label_file.stem] = TALKING_ID

# Add two Discuss candidates
for stem in discuss_candidates:
    selected[stem] = DISCUSS_ID

if len(selected) != 10:
    raise ValueError(
        f"Expected 10 images, but selected {len(selected)}. "
        "Please check the source files."
    )

records = []

for stem, source_class in sorted(selected.items()):
    label_file = label_dir / f"{stem}.txt"

    image_matches = list(image_dir.glob(stem + ".*"))
    image_matches = [
        p for p in image_matches
        if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp"}
    ]

    if not label_file.exists() or not image_matches:
        print("Missing image or label:", stem)
        continue

    image_path = image_matches[0]
    image = cv2.imread(str(image_path))

    if image is None:
        print("Unreadable image:", image_path.name)
        continue

    original_lines = label_file.read_text(
        encoding="utf-8"
    ).splitlines()

    # Keep only the target activity boxes.
    target_lines = []
    for line in original_lines:
        parts = line.split()
        if parts and int(parts[0]) == source_class:
            # Convert selected activity to the single class ID 0
            target_lines.append("0 " + " ".join(parts[1:]))

    if not target_lines:
        print("No target annotation:", stem)
        continue

    destination_image = out_images / image_path.name
    destination_label = out_labels / f"{stem}.txt"

    shutil.copy2(image_path, destination_image)
    destination_label.write_text(
        "\n".join(target_lines) + "\n",
        encoding="utf-8"
    )

    height, width = image.shape[:2]

    records.append([
        image_path.name,
        "Talking each other" if source_class == TALKING_ID else "Discuss",
        "Side_Talking",
        width,
        height,
        len(target_lines),
        "Provisional - requires final review"
    ])

with open(output / "Side_Talking_metadata.csv",
          "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow([
        "image_filename", "original_class", "activity_class",
        "image_width", "image_height", "target_annotations",
        "review_status"
    ])
    writer.writerows(records)

print("\n===== SIDE TALKING PREPARATION =====")
print("Images copied:", len(records))
print("Labels created:", len(records))
print("Metadata rows:", len(records))
print("Output folder:", output.resolve())
