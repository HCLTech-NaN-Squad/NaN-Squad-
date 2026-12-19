"""Package the readiness or commit Lambda with only its required modules."""
from argparse import ArgumentParser
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]


def package(gate="readiness"):
    destination = ROOT / ".private" / f"{gate}.zip"
    destination.parent.mkdir(exist_ok=True)
    with ZipFile(destination, "w", ZIP_DEFLATED) as archive:
        entry = "lakehouse/readiness.py" if gate == "readiness" else "handler.py"
        archive.write(ROOT / entry, entry)
        for module in ("__init__", "bronze", "storage"):
            path = Path("lakehouse") / f"{module}.py"
            archive.write(ROOT / path, path.as_posix())
    print(destination)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("gate", choices=("readiness", "commit"), nargs="?", default="readiness")
    package(parser.parse_args().gate)
