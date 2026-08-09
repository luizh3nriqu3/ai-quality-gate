import json
from pathlib import Path

from src.core.contracts import GoldenDataset


def load_dataset(path: str) -> GoldenDataset:
    dataset_path = Path(path)

    with open(dataset_path, encoding="utf-8") as file:
        data = json.load(file)

    return GoldenDataset.model_validate(data)