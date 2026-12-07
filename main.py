"""Competition entry emitter for the One-Liner Open AI agent joke submission.

Reads ``line.txt`` next to this script and writes its exact UTF-8 bytes to
``entry.txt`` inside the directory specified by ``MAKEFUN_OUTPUT_DIR`` (or
``/output`` by default).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Treat both unset and empty MAKEFUN_OUTPUT_DIR as the default grader path.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt deterministically to MAKEFUN_OUTPUT_DIR/entry.txt with mode 0644."""
    # Resolve line.txt relative to this script so execution from any cwd works.
    script_dir = Path(__file__).resolve().parent
    source_path = script_dir / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Preserve exact UTF-8 bytes and ensure world-readable permissions for the grader.
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
