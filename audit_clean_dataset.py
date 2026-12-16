
from pathlib import Path
from collections import defaultdict
import cv2

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed" / "unified_clean"

IMAGE_DIR = DATA / "images"
LABEL_DIR = DATA / "labels"

classes = {
    0: "Attending",
    1: "Looking_Back",
    2: "Side_Talking",
    3: "Using_Mobile_Phone",
    4: "Sleeping"
}

images = list(IMAGE_DIR.glob("*"))
labels = list(LABEL_DIR.glob("*.txt"))

missing = []
invalid = 0
empty = 0
unreadable = 0
class_images = defaultdict(set)
class_boxes = defaultdict(int)

for image in images:

    label = LABEL_DIR / (image.stem + ".txt")

    if not label.exists():
        missing.append(image.name)
        continue

    if cv2.imread(str(image)) is None:
        unreadable += 1

    lines = label.read_text(encoding="utf-8").splitlines()

    if not lines:
        empty += 1

    for line in lines:
        p = line.split()

        try:
            if len(p) != 5:
                raise ValueError()

            cid = int(p[0])
            x, y, w, h = map(float, p[1:])

            if cid not in classes:
                raise ValueError()

            if not all(0 <= v <= 1 for v in [x, y, w, h]):
                raise ValueError()

            if w <= 0 or h <= 0:
                raise ValueError()

            class_images[cid].add(image.name)
            class_boxes[cid] += 1

        except ValueError:
            invalid += 1

print("\n===== CLEAN DATASET AUDIT =====")
print("Images:", len(images))
print("Labels:", len(labels))
print("Missing labels:", len(missing))
print("Empty labels:", empty)
print("Invalid annotations:", invalid)
print("Unreadable images:", unreadable)

print("\n===== CLASS DISTRIBUTION =====")
for cid, name in classes.items():
    print(
        f"{cid} - {name}: "
        f"{len(class_images[cid])} images, "
        f"{class_boxes[cid]} annotations"
    )

if (
    len(images) == len(labels)
    and not missing
    and empty == 0
    and invalid == 0
    and unreadable == 0
):
    print("\nSTATUS: CLEAN DATASET AUDIT PASSED")
else:
    print("\nSTATUS: REVIEW REQUIRED")
