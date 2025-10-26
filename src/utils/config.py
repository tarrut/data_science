# config_loader.py
from pathlib import Path
from hydra import compose, initialize_config_dir

def load_config(
    config_dir: str = "config",
    config_name: str = "config",
    overrides: list[str] | None = None,
    version_base: str | None = "1.3",
):
    abs_dir = str(Path(config_dir).expanduser().resolve())
    with initialize_config_dir(version_base=version_base, config_dir=abs_dir, job_name="app"):
        return compose(config_name=config_name, overrides=list(overrides or []))
