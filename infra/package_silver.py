"""Build one immutable Silver release folder for manual upload to S3."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
MODULES = ("__init__", "bronze", "storage", "silver", "parquet", "silver_job")


def package():
    script = (ROOT / "silver_entry.py").read_bytes()
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for module in MODULES:
            relative = f"lakehouse/{module}.py"
            archive.writestr(ZipInfo(relative), (ROOT / relative).read_bytes(), compress_type=ZIP_DEFLATED)
    library = buffer.getvalue()
    release = sha256(script + library).hexdigest()[:16]
    directory = ROOT / ".private" / "scripts" / "silver" / release
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "silver_entry.py").write_bytes(script)
    (directory / "silver_lib.zip").write_bytes(library)
    print(f"ReleaseId={release}")
    print(directory)
    return directory


if __name__ == "__main__":
    package()
