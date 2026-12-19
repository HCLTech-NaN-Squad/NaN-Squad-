"""Build a Silver or Gold release folder for manual upload to S3."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
MODULES = ("__init__", "bronze", "storage", "glue_common")


def package(layer):
    entry = f"{layer}.py"
    script = (ROOT / "lakehouse" / entry).read_bytes()
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for module in MODULES:
            relative = f"lakehouse/{module}.py"
            archive.writestr(ZipInfo(relative), (ROOT / relative).read_bytes(), compress_type=ZIP_DEFLATED)
    library = buffer.getvalue()
    release = sha256(script + library).hexdigest()[:16]
    directory = ROOT / ".private" / "scripts" / layer / release
    directory.mkdir(parents=True, exist_ok=True)
    (directory / entry).write_bytes(script)
    (directory / f"{layer}_lib.zip").write_bytes(library)
    print(f"ReleaseId={release}")
    print(directory)
    return directory


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("layer", choices=("silver", "gold"))
    package(parser.parse_args().layer)
