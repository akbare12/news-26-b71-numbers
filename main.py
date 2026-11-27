#!/usr/bin/env python3
"""news-26-b71-numbers - layout V69 (make.fun news-image-20261126).

Stdlib-only entry point. The graded image is rendered at build time by
gen.py (Pillow) and committed as entry.png; this file only copies that
committed image into the grader output directory. It never runs gen.py
and never writes inside the repository.
"""
import os
import shutil


REPO_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_NAME = "entry.png"
FALLBACK_DIR = "out"


def output_dir():
    """Grader output dir, or a local fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_DIR)


def source_path():
    """Path of the committed entry image next to this file."""
    return os.path.join(REPO_DIR, SOURCE_NAME)


def destination_path(out_dir):
    """Where the image must land for the grader."""
    return os.path.join(out_dir, SOURCE_NAME)


def ensure_output_dir(out_dir):
    """Create the output dir if needed; return it unchanged."""
    os.makedirs(out_dir, exist_ok=True)
    return out_dir


def copy_entry(src, dst):
    """Copy the committed image to the output dir."""
    shutil.copyfile(src, dst)
    return dst


def verify_copy(src, dst):
    """The copy must exist, match the source size, and be a PNG."""
    if not os.path.isfile(dst):
        raise SystemExit("copy missing: %s" % dst)
    if os.path.getsize(src) != os.path.getsize(dst):
        raise SystemExit("size mismatch: %s vs %s" % (src, dst))
    with open(dst, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("not a PNG: %s" % dst)
    return True


def run():
    """Copy entry.png to MAKEFUN_OUTPUT_DIR and verify the copy."""
    out = ensure_output_dir(output_dir())
    src = source_path()
    if not os.path.isfile(src):
        raise SystemExit("source missing: %s" % src)
    dst = copy_entry(src, destination_path(out))
    verify_copy(src, dst)
    print("copied %s -> %s" % (src, dst))
    return dst


if __name__ == "__main__":
    run()
