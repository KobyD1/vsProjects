from config import AppConfig, load_config


def run_job(cfg: AppConfig) -> None:
    print(f"Running {cfg.service.name} with timeout={cfg.service.timeout_seconds}s")
    print(f"Writing to {cfg.storage.output_dir} (overwrite={cfg.storage.overwrite})")


if __name__ == "__main__":
    app_config = load_config("config.yaml")
    run_job(app_config)
