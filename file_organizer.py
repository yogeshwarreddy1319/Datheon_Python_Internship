"""
Task 3: Automated File Organizer & Cleanup Utility
Organizes files into folders based on file extension.

Safety features:
- Preview mode is ON by default.
- Files are moved only when you pass --apply.
- Existing filenames are never overwritten; a numbered name is chosen instead.
- Only files directly inside the selected folder are organized (subfolders are untouched).
"""

from pathlib import Path
import argparse
import shutil

CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".ppt", ".pptx", ".xls", ".xlsx", ".csv"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".m4a", ".ogg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".java", ".c", ".cpp", ".js", ".html", ".css", ".sql"},
}

def category_for(file_path: Path) -> str:
    extension = file_path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"

def unique_destination(destination: Path) -> Path:
    """Return a free destination path without overwriting an existing file."""
    if not destination.exists():
        return destination

    counter = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        counter += 1

def organize_folder(folder: Path, apply_changes: bool = False) -> tuple[int, int]:
    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a folder: {folder}")

    moved = 0
    planned = 0
    for item in sorted(folder.iterdir(), key=lambda path: path.name.lower()):
        if not item.is_file():
            continue

        category = category_for(item)
        target_folder = folder / category
        destination = unique_destination(target_folder / item.name)
        planned += 1

        if apply_changes:
            target_folder.mkdir(exist_ok=True)
            destination = unique_destination(target_folder / item.name)
            shutil.move(str(item), str(destination))
            print(f"MOVED: {item.name} -> {category}/{destination.name}")
            moved += 1
        else:
            print(f"PREVIEW: {item.name} -> {category}/{destination.name}")

    return planned, moved

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sort files into folders by file type. Preview first; use --apply to move files."
    )
    parser.add_argument(
        "folder",
        nargs="?",
        default=".",
        help="Folder to organize (default: current folder)",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files. Without this flag, only preview the changes.",
    )
    args = parser.parse_args()

    folder = Path(args.folder).expanduser().resolve()
    try:
        planned, moved = organize_folder(folder, apply_changes=args.apply)
    except (FileNotFoundError, NotADirectoryError, PermissionError) as error:
        print(f"ERROR: {error}")
        raise SystemExit(1)

    if args.apply:
        print(f"\nCompleted. {moved} file(s) moved.")
    else:
        print(f"\nPreview complete. {planned} file(s) would be organized.")
        print("If the preview looks correct, run again with --apply to move files.")

if __name__ == "__main__":
    main()
