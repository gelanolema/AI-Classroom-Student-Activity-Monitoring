
from pathlib import Path
import cv2
import math

root = Path("data/raw/student_behavior_dataset")
image_dir = root / "train" / "images"
label_dir = root / "train" / "labels"

class_names = [
    "Hand raise", "Lab assignment", "Not doing anything",
    "Talking each other", "Write", "confused state", "discuss",
    "frustrated", "laughing", "listening", "read", "stand",
    "student seminar", "student teaching", "teacher",
    "teacher asking question", "teacher clarifying doubts",
    "teacher teaching", "yawning"
]

target_ids = {3, 6}
records = {}

for label_file in label_dir.glob("*.txt"):
    lines = label_file.read_text(encoding="utf-8").splitlines()
    found = set()

    for line in lines:
        parts = line.split()
        if parts:
            class_id = int(parts[0])
            if class_id in target_ids:
                found.add(class_id)

    if found:
        records[label_file.stem] = found

items = sorted(records.items())

thumb_w, thumb_h = 320, 260
columns = 3
rows = math.ceil(len(items) / columns)

sheet = 255 * __import__("numpy").ones(
    (rows * thumb_h, columns * thumb_w, 3),
    dtype="uint8"
)

for index, (stem, ids) in enumerate(items):
    image_path = next(
        (p for p in image_dir.glob("*")
         if p.stem == stem), None
    )

    if image_path is None:
        continue

    image = cv2.imread(str(image_path))
    if image is None:
        continue

    image = cv2.resize(image, (thumb_w, 220))

    x = (index % columns) * thumb_w
    y = (index // columns) * thumb_h

    sheet[y:y+220, x:x+thumb_w] = image

    labels = ", ".join(class_names[i] for i in sorted(ids))
    cv2.putText(
        sheet, f"{index+1}. {labels}",
        (x+5, y+242),
        cv2.FONT_HERSHEY_SIMPLEX, 0.48,
        (0, 0, 0), 1
    )

output = Path("reports/discuss_review_contact_sheet.jpg")
output.parent.mkdir(parents=True, exist_ok=True)
cv2.imwrite(str(output), sheet)

print("Candidate images:", len(items))
print("Contact sheet saved:", output.resolve())
