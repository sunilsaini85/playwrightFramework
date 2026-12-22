import json
from pathlib import Path
from typing import Any


def load_json_data(file_name: str) -> Any:
    data_path = Path(__file__).resolve().parents[1] / "TestData" / file_name
    with data_path.open(encoding="utf-8") as data_file:
        return json.load(data_file)
