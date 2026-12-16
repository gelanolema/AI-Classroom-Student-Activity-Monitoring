
from pathlib import Path
import shutil
import csv

ROOT = Path(__file__).resolve().parent

SOURCE = ROOT / "data" / "processed" / "unified"
OUTPUT = ROOT / "data" / "processed" / "unified_clean"

SOURCE_IMAGES = SOURCE / "images"
SOURCE_LABELS = SOURCE / "labels"

OUTPUT_IMAGES = OUTPUT / "images"
OUTPUT_LABELS = OUTPUT / "labels"

OUTPUT_IMAGES.mkdir(parents=True, exist_ok=True)
OUTPUT_LABELS.mkdir(parents=True, exist_ok=True)

removed = 0
kept = 0
empty_after_repair = 0
problems = []

for image_path in SOURCE_IMAGES.iterdir():

    if not image_path.is_file():
        continue

    shutil.copy2(image_path, OUTPUT_IMAGES / image_path.name)

    label_path = SOURCE_LABELS / (image_path.stem + ".txt")
    output_label = OUTPUT_LABELS / (image_path.stem + ".txt")

    valid_lines = []

    if label_path.exists():

        with open(label_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        for line_number, line in enumerate(lines, start=1):

            parts = line.strip().split()

            try:
                if len(parts) != 5:
                    raise ValueError("Wrong number of values")

                class_id = int(parts[0])
                x, y, w, h = map(float, parts[1:])

                if class_id not in range(5):
                    raise ValueError("Invalid class ID")

                if not all(0 <= v <= 1 for v in [x, y, w, h]):
                    raise ValueError("Coordinate outside 0-1")

                if w <= 0 or h <= 0:
                    raise ValueError("Zero or negative width/height")

                valid_lines.append(
                    f"{class_id} {x} {y} {w} {h}\n"
                )
                kept += 1

            except ValueError as error:
                removed += 1
                problems.append([
                    image_path.name,
                    line_number,
                    str(error),
                    line.strip()
                ])

    else:
        problems.append([
            image_path.name, "",
            "Missing source label", ""
        ])

    if not valid_lines:
        empty_after_repair += 1

    with open(output_label, "w", encoding="utf-8") as f:
        f.writelines(valid_lines)

# Save repair log
with open(
    OUTPUT / "repair_log.csv",
    "w",
    newline="",
    encoding="utf-8-sig"
) as f:

    writer = csv.writer(f)
    writer.writerow([
        "image_filename",
        "line_number",
        "reason",
        "original_annotation"
    ])
    writer.writerows(problems)

# Copy metadata
metadata = SOURCE / "unified_metadata.csv"
if metadata.exists():
    shutil.copy2(metadata, OUTPUT / "unified_metadata.csv")

print("\n===== ANNOTATION REPAIR REPORT =====")
print("Images copied:", len(list(OUTPUT_IMAGES.iterdir())))
print("Label files created:", len(list(OUTPUT_LABELS.iterdir())))
print("Valid annotations kept:", kept)
print("Invalid annotations removed:", removed)
print("Images with empty labels after repair:", empty_after_repair)
print("Repair log:", OUTPUT / "repair_log.csv")
print("Clean dataset:", OUTPUT)
