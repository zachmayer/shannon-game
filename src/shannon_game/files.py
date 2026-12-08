"""Cache files, each written whole or not at all: a run that stops partway leaves no half-written file."""

import json
import tempfile
from collections.abc import Mapping
from pathlib import Path


def write_json(file: Path, record: Mapping[str, object]) -> None:
    file.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=file.parent, suffix=".partial", delete=False) as partial:
        partial.write(json.dumps(record, ensure_ascii=False) + "\n")
    Path(partial.name).replace(file)
