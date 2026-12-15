from dataclasses import dataclass
from pathlib import Path
import yaml

@dataclass(frozen=True)
class ServiceConfig:
    name: str
    timeout_seconds: int


@dataclass(frozen=True)
class StorageConfig:
    output_dir: str
    overwrite: bool


@dataclass(frozen=True)
class AppConfig:
    service: ServiceConfig
    storage: StorageConfig


def load_config(path: str | Path = "config.yaml") -> AppConfig:
    with Path(path).open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file) or {}

    return AppConfig(
        service=ServiceConfig(**data["service"]),
        storage=StorageConfig(**data["storage"]),
    )
