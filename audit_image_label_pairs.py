
from pathlib import Path

root = Path("data/raw")
datasets = [
    "classroom_dataset",
    "classroom_monitoring_dataset",
    "student_behavior_dataset"
]

extensions = {".jpg", ".jpeg", ".png", ".bmp"}

total_images = 0
total_labels = 0
missing_labels = 0
orphan_labels = 0

for name in datasets:
    dataset = root / name

    print(f"\n===== {name} =====")

    for split in ["train", "valid", "test"]:
        image_dir = dataset / split / "images"
        label_dir = dataset / split / "labels"

        if not image_dir.exists():
            continue

        images = {
            p.stem for p in image_dir.iterdir()
            if p.suffix.lower() in extensions
        }

        labels = {
            p.stem for p in label_dir.glob("*.txt")
        } if label_dir.exists() else set()

        missing = images - labels
        orphan = labels - images

        total_images += len(images)
        total_labels += len(labels)
        missing_labels += len(missing)
        orphan_labels += len(orphan)

        print(f"\n{split}:")
        print("Images:", len(images))
        print("Labels:", len(labels))
        print("Images without labels:", len(missing))
        print("Labels without images:", len(orphan))

print("\n===== FINAL PAIRING AUDIT =====")
print("Total images:", total_images)
print("Total label files:", total_labels)
print("Images without labels:", missing_labels)
print("Labels without images:", orphan_labels)
