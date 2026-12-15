import os
from pathlib import Path
import re
import yaml

folder = Path.cwd()/"devOpsJB"/"files_v2"

PATTERN = re.compile(r"\$\{([A-Z0-9_]+)(?::-([^}]*))?\}")


def resolve_env_vars(value):
    if isinstance(value, str):
        def _replace(match):
            var_name = match.group(1)
            default_val = match.group(2)
            if var_name in os.environ:
                return os.environ[var_name]
            if default_val is not None:
                return default_val
            raise ValueError(f"Missing required environment variable: {var_name}")

        return PATTERN.sub(_replace, value)

    if isinstance(value, dict):
        return {k: resolve_env_vars(v) for k, v in value.items()}

    if isinstance(value, list):
        return [resolve_env_vars(item) for item in value]

    return value


with open(folder/"config.yaml", "r", encoding="utf-8") as f:
    raw_config = yaml.safe_load(f)
    print ("debug")

config = resolve_env_vars(raw_config)
