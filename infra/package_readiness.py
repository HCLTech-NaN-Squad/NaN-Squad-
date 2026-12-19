"""Package only the read-only gate and its standard library dependencies."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]


def package():
    destination = ROOT / ".private" / "readiness.zip"
    destination.parent.mkdir(exist_ok=True)
    with ZipFile(destination, "w", ZIP_DEFLATED) as archive:
        for module in ("__init__", "bronze", "storage", "readiness"):
            path = Path("lakehouse") / f"{module}.py"
            archive.write(ROOT / path, path.as_posix())
    print(destination)


if __name__ == "__main__":
    package()
