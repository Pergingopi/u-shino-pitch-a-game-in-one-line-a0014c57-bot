#!/usr/bin/env python3
"""One-line game pitch writer: drops a single deterministic entry.txt into a clean output folder."""

import os
import shutil
import sys

PITCH = "You play a retired lighthouse keeper who relights dead stars by fishing lost memories from a drowned sea \u2014 every catch rewires the sky."

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_MODE = 0o644


def pick_output_dir(args):
    """Return the output folder: the first argument, or /output when none is given."""
    return args[0] if args else DEFAULT_OUTPUT_DIR


def discard_item(item):
    """Remove a single child of the output folder, be it a file, a link, or a whole tree."""
    if os.path.isdir(item) and not os.path.islink(item):
        shutil.rmtree(item)
    else:
        os.unlink(item)


def empty_output_dir(folder):
    """Sweep out everything inside folder, leaving the folder itself standing."""
    for child in os.listdir(folder):
        discard_item(os.path.join(folder, child))


def prepare_output_dir(folder):
    """Create folder if it is missing, then clear out whatever it already holds."""
    os.makedirs(folder, exist_ok=True)
    empty_output_dir(folder)


def write_entry(folder):
    """Write the pitch to entry.txt as UTF-8 with no trailing newline, then set mode 0644."""
    destination = os.path.join(folder, ENTRY_FILENAME)
    with open(destination, "w", encoding="utf-8", newline="") as stream:
        stream.write(PITCH)
    os.chmod(destination, ENTRY_MODE)


def run(argv):
    """Chain the steps: choose the folder, prepare it, then write the entry."""
    folder = pick_output_dir(argv)
    prepare_output_dir(folder)
    write_entry(folder)


def main():
    run(sys.argv[1:])


if __name__ == "__main__":
    main()
