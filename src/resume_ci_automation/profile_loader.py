from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any
import yaml


DATA_DIR = Path("data")
MASTER_PATH = DATA_DIR / "master.yaml"
PROFILES_DIR = DATA_DIR / "profiles"
LEGACY_RESUME_PATH = DATA_DIR / "resume.yaml"


def _load_yaml(path: Path) -> dict[str, Any]:
    try:
        with path.open("r", encoding="utf-8") as file:
            loaded = yaml.safe_load(file) or {}
    except yaml.YAMLError as exc:
        raise ValueError(f"Error parsing YAML file {path}: {exc}") from exc
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"YAML file not found: {path}") from exc

    if not isinstance(loaded, dict):
        raise ValueError(f"Expected a YAML mapping at root of {path}")
    return loaded


def merge_profile_data(master: dict[str, Any], profile: dict[str, Any]) -> dict[str, Any]:
    """Merge a role profile onto master data.

    Top-level keys in `profile` override `master`, except `skills` which merges
    sub-keys (`languages`, `frameworks`, `tools`, `libraries`, `hobbies`) so a
    profile can override only the skill categories it wants to tailor.
    """
    merged = deepcopy(master)
    for key, value in profile.items():
        if key == "profile":
            continue
        if key == "skills" and isinstance(value, dict) and isinstance(merged.get("skills"), dict):
            for skill_key, skill_val in value.items():
                merged["skills"][skill_key] = deepcopy(skill_val)
        else:
            merged[key] = deepcopy(value)
    return merged


def list_profiles(profiles_dir: Path = PROFILES_DIR) -> list[str]:
    if not profiles_dir.exists():
        return []
    return sorted(p.stem for p in profiles_dir.glob("*.yaml"))


def load_resume_data(profile_name: str | None = None) -> dict[str, Any]:
    """Load merged resume data for a profile, or fall back to data/resume.yaml."""
    if profile_name is None:
        return _load_yaml(LEGACY_RESUME_PATH)

    profile_path = PROFILES_DIR / f"{profile_name}.yaml"
    if not MASTER_PATH.exists():
        return _load_yaml(profile_path)

    master = _load_yaml(MASTER_PATH)
    profile = _load_yaml(profile_path)
    return merge_profile_data(master, profile)
