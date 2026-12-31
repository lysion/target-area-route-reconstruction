"""Inventory explicitly selected local FIT/GPX files without parsing or uploading."""
import argparse
import hashlib
import json
import os
from pathlib import Path


def _walk_error(error):
    raise error  # A silently skipped directory would invalidate the inventory.


def inventory(root: Path) -> dict:
    """List regular FIT/GPX files; symlinks are not followed."""
    if not root.is_dir():
        raise ValueError("input must be an existing directory")
    files = []
    for directory, dirs, names in os.walk(root, followlinks=False, onerror=_walk_error):
        dirs[:] = sorted(d for d in dirs if not (Path(directory) / d).is_symlink())
        for name in sorted(names):
            path = Path(directory) / name
            if path.suffix.lower() not in {".fit", ".gpx"} or path.is_symlink():
                continue
            row = {"path": path.relative_to(root).as_posix(), "format": path.suffix[1:].lower()}
            try:
                if not path.is_file():
                    row["status"] = "not_regular_file"
                else:
                    digest = hashlib.sha256()
                    with path.open("rb") as source:
                        before = os.fstat(source.fileno())
                        size = 0
                        while chunk := source.read(1024 * 1024):
                            digest.update(chunk)
                            size += len(chunk)
                        after = os.fstat(source.fileno())
                    row["bytes"] = size
                    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns) or size != after.st_size:
                        row["status"] = "changed_during_read"
                    else:
                        row.update(status="hashed", sha256=digest.hexdigest())
            except OSError:
                row["status"] = "read_error"
            files.append(row)
    files.sort(key=lambda row: row["path"])
    first = {}
    for row in files:
        if row["status"] == "hashed":
            digest = row["sha256"]
            if digest in first:
                row["duplicate_of"] = first[digest]
            else:
                first[digest] = row["path"]
    hashed = sum(row["status"] == "hashed" for row in files)
    return {
        "scope": "file_inventory_only",
        "summary": {
            "files": len(files),
            "hashed_files": hashed,
            "unique_byte_contents": len(first),
            "identical_byte_copies": hashed - len(first),
            "unhashed_files": len(files) - hashed,
        },
        "files": files,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="private FIT/GPX directory")
    args = parser.parse_args()
    try:
        result = inventory(args.archive)
    except (OSError, ValueError):
        parser.error("archive is invalid or a directory could not be enumerated")
    print(json.dumps(result, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
