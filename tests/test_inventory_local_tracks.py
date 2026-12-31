import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts.inventory_local_tracks import inventory


class InventoryTests(unittest.TestCase):
    def test_counts_hashes_paths_and_copies(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "z").mkdir()
            (root / "a.FIT").write_bytes(b"synthetic")
            (root / "z" / "copy.gpx").write_bytes(b"synthetic")
            (root / "z" / "other.gpx").write_bytes(b"different")
            (root / "ignored.txt").write_bytes(b"synthetic")
            result = inventory(root)
            self.assertEqual(result, inventory(root))
            self.assertEqual(result["scope"], "file_inventory_only")
            self.assertEqual(result["summary"], {
                "files": 3, "hashed_files": 3, "unique_byte_contents": 2,
                "identical_byte_copies": 1, "unhashed_files": 0,
            })
            rows = result["files"]
            self.assertEqual([r["path"] for r in rows], ["a.FIT", "z/copy.gpx", "z/other.gpx"])
            self.assertEqual(rows[0]["sha256"], hashlib.sha256(b"synthetic").hexdigest())
            self.assertEqual(rows[0]["bytes"], 9)
            self.assertEqual(rows[1]["duplicate_of"], "a.FIT")
            self.assertNotIn(str(root), json.dumps(result))

    def test_read_failure_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "example.fit").write_bytes(b"synthetic")
            with patch.object(Path, "open", side_effect=PermissionError):
                result = inventory(root)
            self.assertEqual(result["summary"]["unhashed_files"], 1)
            self.assertEqual(result["files"][0]["status"], "read_error")
            self.assertNotIn("sha256", result["files"][0])

    def test_symlinks_are_not_followed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "real.fit").write_bytes(b"synthetic")
            try:
                (root / "alias.gpx").symlink_to(root / "real.fit")
            except (OSError, NotImplementedError):
                self.skipTest("symlinks unavailable")
            self.assertEqual(inventory(root)["summary"]["files"], 1)

    def test_empty_directory_and_missing_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(inventory(root)["summary"]["files"], 0)
            with self.assertRaises(ValueError):
                inventory(root / "missing")

    def test_cli(self):
        script = Path(__file__).resolve().parents[1] / "scripts" / "inventory_local_tracks.py"
        with tempfile.TemporaryDirectory() as tmp:
            run = subprocess.run([sys.executable, str(script), tmp], check=True, capture_output=True, text=True)
            self.assertEqual(json.loads(run.stdout)["summary"]["files"], 0)
