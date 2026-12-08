"""Verify installed runtime files against the wheel exercised by package CI."""
from importlib.metadata import distribution
from pathlib import Path
import sys
from zipfile import ZipFile


wheel = Path(sys.argv[1])
installed = distribution("controlplane-proto")
with ZipFile(wheel) as archive:
    for entry in archive.infolist():
        if entry.is_dir() or ".dist-info/" in entry.filename:
            continue
        path = installed.locate_file(entry.filename)
        if path.read_bytes() != archive.read(entry):
            raise ValueError(f"Installed runtime file differs from wheel: {entry.filename}")
