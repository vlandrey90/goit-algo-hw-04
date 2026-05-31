import argparse
import shutil
from pathlib import Path


def copy_files_recursive(source_dir: Path, destination_dir: Path) -> None:
    try:
        for item in source_dir.iterdir():
            if item.is_dir():
                copy_files_recursive(item, destination_dir)

            elif item.is_file():
                extension = item.suffix[1:].lower() if item.suffix else "no_extension"

                target_dir = destination_dir / extension
                target_dir.mkdir(parents=True, exist_ok=True)

                target_file = target_dir / item.name

                try:
                    shutil.copy2(item, target_file)
                    print(f"Copied: {item} -> {target_file}")
                except PermissionError:
                    print(f"Permission denied: {item}")
                except OSError as error:
                    print(f"Error copying {item}: {error}")

    except PermissionError:
        print(f"Permission denied to read directory: {source_dir}")
    except FileNotFoundError:
        print(f"Directory not found: {source_dir}")
    except OSError as error:
        print(f"Error reading directory {source_dir}: {error}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Recursively copy files and sort them by extension."
    )

    parser.add_argument(
        "source",
        help="Path to the source directory"
    )

    parser.add_argument(
        "destination",
        nargs="?",
        default="dist",
        help="Path to the destination directory. Default: dist"
    )

    args = parser.parse_args()

    source_dir = Path(args.source)
    destination_dir = Path(args.destination)

    if not source_dir.exists():
        print(f"Source directory does not exist: {source_dir}")
        return

    if not source_dir.is_dir():
        print(f"Source path is not a directory: {source_dir}")
        return

    destination_dir.mkdir(parents=True, exist_ok=True)

    copy_files_recursive(source_dir, destination_dir)

    print("Done!")


if __name__ == "__main__":
    main()