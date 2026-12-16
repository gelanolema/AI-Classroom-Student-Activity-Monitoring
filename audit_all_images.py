
from pathlib import Path
from collections import Counter
import hashlib
import cv2

root = Path("data/raw")

datasets = [
    root / "classroom_dataset",
    root / "classroom_monitoring_dataset",
    root / "student_behavior_dataset"
]

extensions = {".jpg", ".jpeg", ".png", ".bmp"}
seen_hashes = {}
total = 0
duplicates = 0
unreadable = 0
dimensions = Counter()

for dataset in datasets:
    image_dir = dataset / "train" / "images"
    print(f"\n===== {dataset.name} =====")

    files = [
        p for p in image_dir.iterdir()
        if p.suffix.lower() in extensions
    ]

    print("Images found:", len(files))

    for path in files:
        total += 1
        image = cv2.imread(str(path))

        if image is None:
            unreadable += 1
            print("Unreadable:", path.name)
            continue

        height, width = image.shape[:2]
        dimensions[(width, height)] += 1

        digest = hashlib.md5(path.read_bytes()).hexdigest()

        if digest in seen_hashes:
            duplicates += 1
            print("Duplicate:", path.name,
                  "matches:", seen_hashes[digest])
        else:
            seen_hashes[digest] = str(path)

print("\n===== FINAL IMAGE AUDIT =====")
print("Total images:", total)
print("Unreadable images:", unreadable)
print("Exact duplicates:", duplicates)
print("Image dimensions:", dict(dimensions))
