from pathlib import Path

import yaml

from src.core.contracts import PromptConfig


def load_prompt(prompt_path: str) -> PromptConfig:
    path = Path(prompt_path)

    if not path.is_absolute():
        path = Path(__file__).resolve().parent.parent / prompt_path

    with open(path, encoding="utf-8") as file:
        data = yaml.safe_load(file)

    return PromptConfig(
        name=data["name"],
        version=data["version"],
        system_prompt=data["system_prompt"],
        user_prompt=data["user_prompt"],
    )