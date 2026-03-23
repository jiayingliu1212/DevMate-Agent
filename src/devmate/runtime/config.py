from pathlib import Path
import tomllib

_CONFIG = None


def load_config(path: str = "config.toml"):
    global _CONFIG

    if _CONFIG:
        return _CONFIG

    # ⭐⭐⭐ 项目根目录（非常关键）
    project_root = Path(__file__).resolve().parents[3]

    config_path = project_root / path

    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(config_path, "rb") as f:
        _CONFIG = tomllib.load(f)

    return _CONFIG

