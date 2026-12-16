
from pathlib import Path
from collections import defaultdict
import shutil
import csv
import cv2

root = Path("data/raw")

# Dataset folders and their original class names
sources = {
    "classroom_dataset": {
        1: "Attending",
        2: "Attending",
        3: "Sleeping",
        5: "Using_Mobile_Phone",
    },
    "classroom_monitoring_dataset": {
        0: "Attending",
        1: "Attending",
        2: "Attending",
        3: "Sleeping",
        4: "Looking_Back",
        5: "Using_Mobile_Phone",
        6: "Attending",
    },
    "student_behavior_dataset": {
        0: "Attending",
        4: "Attending",
        9: "Attending",
        10: "Attending",
    }
}

extensions = {".jpg", ".jpeg", ".png", ".bmp"}

for class_name in [
    "Attending",
    "Looking_Back",
    "Using_Mobile_Phone",
    "Sleeping"
]:
    folder = Path("data/processed") / class_name
    (folder / "images").mkdir(parents=True, exist_ok=True)
    (folder / "labels").mkdir(parents=True, exist_ok=True)

    rows = []
    seen_hashes = set()

    for dataset_name, mapping in sources.items():
        dataset = root / dataset_name

        for split in ["train", "valid", "test"]:
            image_dir = dataset / split / "images"
            label_dir = dataset / split / "labels"

            if not image_dir.exists():
                continue

            for label_file in label_dir.glob("*.txt"):
                lines = label_file.read_text(
                    encoding="utf-8"
                ).splitlines()

                selected = []
                for line in lines:
                    parts = line.split()
                    if not parts:
                        continue

                    class_id = int(parts[0])

                    if mapping.get(class_id) == class_name:
                        selected.append(
                            "0 " + " ".join(parts[1:])
                        )

                if not selected:
                    continue

                matches = [
                    p for p in image_dir.glob(label_file.stem + ".*")
                    if p.suffix.lower() in extensions
                ]

                if not matches:
                    continue

                image_path = matches[0]
                image = cv2.imread(str(image_path))

                if image is None:
                    continue

                import hashlib
                digest = hashlib.md5(
                    image_path.read_bytes()
                ).hexdigest()

                if digest in seen_hashes:
                    continue
                seen_hashes.add(digest)

                out_images = folder / "images"
                out_labels = folder / "labels"

                # Avoid filename collisions
                new_name = dataset_name + "__" + image_path.name

                shutil.copy2(image_path, out_images / new_name)
                (out_labels / (Path(new_name).stem + ".txt")).write_text(
                    "\n".join(selected) + "\n",
                    encoding="utf-8"
                )

                height, width = image.shape[:2]
                rows.append([
                    new_name, class_name, width, height,
                    len(selected), dataset_name,
                    "Provisional - semantic review required"
                ])

    csv_path = folder / f"{class_name}_metadata.csv"

    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow([
            "image_filename", "activity_class",
            "image_width", "image_height",
            "target_annotations", "source_dataset",
            "review_status"
        ])
        writer.writerows(rows)

    print(f"\n{class_name}:")
    print("Images:", len(rows))
    print("Labels:", len(rows))
    print("Metadata rows:", len(rows))

print("\nRemaining classes prepared.")
