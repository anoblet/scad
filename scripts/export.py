#!/usr/bin/env python3
"""Export OpenSCAD models to 3MF beside their source files by default."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("models", nargs="+", type=Path, metavar="MODEL.scad")
    parser.add_argument("--openscad", help="OpenSCAD executable or AppImage path")
    parser.add_argument("-f", "--format", dest="formats", action="append",
                        metavar="EXT", help="OpenSCAD output extension (repeatable)")
    parser.add_argument("-D", dest="defines", action="append", default=[],
                        help="OpenSCAD parameter override (repeatable)")
    args = parser.parse_args()

    models = [path.resolve() for path in args.models]
    for path in models:
        if path.suffix.lower() != ".scad" or not path.is_file():
            parser.error(f"Expected an existing .scad file: {path}")
    formats = list(dict.fromkeys(ext.lower().lstrip(".") for ext in args.formats or []))
    for ext in formats:
        if not ext.isascii() or not ext.isalnum() or ext == "scad":
            parser.error(f"Invalid export format: {ext!r}")

    images = sorted((ROOT / "bin").glob("OpenSCAD*.AppImage"))
    executable = args.openscad or (str(images[0]) if len(images) == 1 else shutil.which("openscad"))
    if executable is None:
        parser.error("Pass --openscad with the path to an OpenSCAD executable")
    if Path(executable).is_file():
        executable = str(Path(executable).resolve())

    command = [executable, "--hardwarnings"]
    for define in args.defines:
        command.extend(["-D", define])
    env = dict(os.environ)
    env.setdefault("QT_QPA_PLATFORM", "offscreen")
    env.setdefault("APPIMAGE_EXTRACT_AND_RUN", "1")

    try:
        for path in models:
            arguments = list(command)
            for ext in formats or ["3mf"]:
                arguments.extend(["-o", str(path.with_suffix(f".{ext}"))])
            subprocess.run([*arguments, str(path)], env=env, check=True)
    except (OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Export failed: {error}\n")


if __name__ == "__main__":
    main()
