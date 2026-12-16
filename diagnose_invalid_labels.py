
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent
LABEL_DIR = ROOT / "data" / "processed" / "unified" / "labels"

reasons = Counter()
examples = []

for label_path in LABEL_DIR.glob("*.txt"):

    with open(label_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    for line_number, line in enumerate(lines, start=1):
        parts = line.strip().split()

        reason = None

        if len(parts) != 5:
            reason = "Wrong number of values"
        else:
            try:
                class_id = int(parts[0])
                x, y, w, h = map(float, parts[1:])

                if class_id not in range(5):
                    reason = "Invalid class ID"
                elif not all(0 <= v <= 1 for v in [x, y, w, h]):
                    reason = "Coordinate outside 0-1"
                elif w <= 0 or h <= 0:
                    reason = "Zero or negative width/height"

            except ValueError:
                reason = "Non-numeric value"

        if reason:
            reasons[reason] += 1

            if len(examples) < 20:
                examples.append(
                    (label_path.name, line_number, reason, line.strip())
                )

print("\n===== INVALID ANNOTATION DIAGNOSIS =====")

for reason, count in reasons.items():
    print(reason, ":", count)

print("\n===== FIRST 20 EXAMPLES =====")

for item in examples:
    print(item)

print("\nTotal invalid lines:", sum(reasons.values()))
