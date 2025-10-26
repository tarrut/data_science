from pathlib import Path
from omegaconf import DictConfig
from hydra import compose, initialize_config_dir
from typing import Optional, List

def load_config(
    config_dir: str = "config",
    config_name: str = "config",
    overrides: Optional[List[str]] = None,
    version_base: Optional[str] = "1.3",
) -> DictConfig:
    
    abs_dir = str(Path(config_dir).expanduser().resolve())
    with initialize_config_dir(version_base=version_base, config_dir=abs_dir, job_name="app"):
        return compose(config_name=config_name, overrides=list(overrides or []))
