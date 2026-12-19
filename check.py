"""Print or check a candidate directory fingerprint. Python 3.10+."""
import argparse
import hashlib
import json
from pathlib import Path
import stat
import sys


def fingerprint(root):
    def inspect(path):
        info = path.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 1024:
            raise ValueError(f"Linked path refused: {path}")
        return info.st_mode

    def walk(folder):
        for path in sorted(folder.iterdir(), key=lambda item: item.name):
            mode = inspect(path)
            if stat.S_ISDIR(mode):
                yield from walk(path)
            elif stat.S_ISREG(mode):
                digest = hashlib.sha256()
                with path.open("rb") as stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                        digest.update(chunk)
                yield (path.relative_to(root).as_posix(), digest.hexdigest())
            else:
                raise ValueError(f"Unsupported file: {path}")

    if not stat.S_ISDIR(inspect(root)):
        raise ValueError("Expected a directory")
    rows = list(walk(root))
    if not rows:
        raise ValueError("Empty candidate")
    data = json.dumps(rows, separators=(",", ":")).encode("ascii")
    return len(rows), hashlib.sha256(data).hexdigest()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--expect", help="Expected SHA-256 from original handoff")
    args = parser.parse_args()
    try:
        count, actual = fingerprint(args.directory)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"{count} files | SHA-256 {actual}")
    if args.expect is not None:
        if actual != args.expect.lower():
            sys.exit("MISMATCH")
        print("MATCH")
