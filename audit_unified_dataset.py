
from pathlib import Path
from collections import defaultdict
import cv2

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed" / "unified"

IMAGE_DIR = DATA / "images"
LABEL_DIR = DATA / "labels"

class_names = {
    0: "Attending",
    1: "Looking_Back",
    2: "Side_Talking",
    3: "Using_Mobile_Phone",
    4: "Sleeping"
}

image_count = 0
label_count = 0
empty_labels = 0
invalid_lines = 0
missing_labels = []
class_images = defaultdict(set)
class_annotations = defaultdict(int)

image_extensions = {".jpg", ".jpeg", ".png", ".bmp"}

for image_path in IMAGE_DIR.iterdir():

    if image_path.suffix.lower() not in image_extensions:
        continue

    image_count += 1

    label_path = LABEL_DIR / (image_path.stem + ".txt")

    if not label_path.exists():
        missing_labels.append(image_path.name)
        continue

    label_count += 1

    with open(label_path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    if not lines:
        empty_labels += 1

    for line in lines:
        parts = line.split()

        if len(parts) != 5:
            invalid_lines += 1
            continue

        try:
            class_id = int(parts[0])
            x, y, w, h = map(float, parts[1:])

            if class_id not in class_names:
                invalid_lines += 1
                continue

            if not all(0 <= v <= 1 for v in [x, y, w, h]):
                invalid_lines += 1
                continue

            if w <= 0 or h <= 0:
                invalid_lines += 1
                continue

            class_images[class_id].add(image_path.name)
            class_annotations[class_id] += 1

        except ValueError:
            invalid_lines += 1

print("\n===== UNIFIED DATASET AUDIT =====")
print("Total images:", image_count)
print("Total labels:", label_count)
print("Missing labels:", len(missing_labels))
print("Empty labels:", empty_labels)
print("Invalid annotation lines:", invalid_lines)

print("\n===== CLASS DISTRIBUTION =====")

for class_id, name in class_names.items():
    print(
        f"{class_id} - {name}: "
        f"{len(class_images[class_id])} images, "
        f"{class_annotations[class_id]} annotations"
    )

print("\n===== IMAGE READABILITY =====")

unreadable = 0

for image_path in IMAGE_DIR.iterdir():
    if image_path.suffix.lower() in image_extensions:
        image = cv2.imread(str(image_path))
        if image is None:
            unreadable += 1

print("Unreadable images:", unreadable)

if (
    image_count == label_count
    and not missing_labels
    and invalid_lines == 0
    and unreadable == 0
):
    print("\nSTATUS: BASIC DATASET AUDIT PASSED")
else:
    print("\nSTATUS: REVIEW REQUIRED")
