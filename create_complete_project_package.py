from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
ZIP_PATH = ROOT / "Classroom_Student_Activity_Monitoring_Complete_Project.zip"

INCLUDE_DIRS = [
    "app",
    "data",
    "models",
    "notebooks",
    "reports",
    "results",
    "runs",
]

EXCLUDE_DIRS = {
    "__pycache__",
    ".git",
}

EXCLUDE_SUFFIXES = {
    ".pyc",
    ".cache",
}

files_added = 0
total_bytes = 0

print("Creating complete project ZIP...")

with zipfile.ZipFile(
    ZIP_PATH, "w",
    compression=zipfile.ZIP_DEFLATED,
    compresslevel=1
) as archive:

    # Include project folders
    for folder_name in INCLUDE_DIRS:
        folder = ROOT / folder_name

        if not folder.exists():
            print("Skipped missing folder:", folder_name)
            continue

        for path in folder.rglob("*"):
            if not path.is_file():
                continue

            if any(part in EXCLUDE_DIRS for part in path.parts):
                continue

            if path.suffix.lower() in EXCLUDE_SUFFIXES:
                continue

            archive.write(path, path.relative_to(ROOT))
            files_added += 1
            total_bytes += path.stat().st_size

    # Include root Python scripts
    for path in ROOT.glob("*.py"):
        if path.name == Path(__file__).name:
            continue
        archive.write(path, path.relative_to(ROOT))
        files_added += 1
        total_bytes += path.stat().st_size

    # Include important root files
    root_files = [
        "README.txt",
        "requirements.txt",
        "yolov8n.pt",
    ]

    for filename in root_files:
        path = ROOT / filename
        if path.is_file():
            archive.write(path, path.relative_to(ROOT))
            files_added += 1
            total_bytes += path.stat().st_size

print("\nZIP CREATION COMPLETED")
print("Output:", ZIP_PATH.name)
print("Files included:", files_added)
print("Original data size (MB):", round(total_bytes / (1024 * 1024), 2))
print("ZIP size (MB):", round(ZIP_PATH.stat().st_size / (1024 * 1024), 2))