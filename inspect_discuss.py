from pathlib import Path

folder = Path("data/raw/student_behavior_dataset")

names = [
    "Talking each other",
    "discuss"
]

class_names = [
    "Hand raise", "Lab assignment", "Not doing anything",
    "Talking each other", "Write", "confused state", "discuss",
    "frustrated", "laughing", "listening", "read", "stand",
    "student seminar", "student teaching", "teacher",
    "teacher asking question", "teacher clarifying doubts",
    "teacher teaching", "yawning"
]

for class_name in names:
    class_id = class_names.index(class_name)
    matched_images = []

    for label_file in (folder / "train" / "labels").glob("*.txt"):
        lines = label_file.read_text(encoding="utf-8").splitlines()

        if any(line.strip() and int(line.split()[0]) == class_id
               for line in lines):
            matched_images.append(label_file.stem)

    print(f"\n{class_name} (class ID {class_id})")
    print("Images:", len(matched_images))
    for name in matched_images:
        print(name)