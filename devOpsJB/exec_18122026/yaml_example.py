from pathlib import Path
import yaml

config_path = Path(__file__).parent / "config.yaml"

with config_path.open("r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

logs = config["paths"]["log_file"]

print ("end code")
