import json
from pathlib import Path

from pydantic import ValidationError

from .models import DataRegistry


def load_registry(path: str | Path) -> DataRegistry:
    """Load and validate the versioned source registry JSON file."""
    try:
        with Path(path).open(encoding="utf-8") as handle:
            payload = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"could not read registry {path}: {exc}") from exc
    try:
        return DataRegistry.model_validate(payload)
    except ValidationError as exc:
        raise ValueError(f"invalid dataset registry {path}: {exc}") from exc
