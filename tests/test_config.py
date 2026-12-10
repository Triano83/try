"""Configuration validation and safety tests."""
import json
from pathlib import Path

import pytest

from pacman_game.config import ConfigError, load_config


def test_defaults(tmp_path: Path) -> None:
    """Missing keys use defaults and preserve ten levels."""
    path = tmp_path / "config.json"
    path.write_text("# comment\n{}", encoding="utf-8")
    config = load_config(str(path))
    assert config.lives == 3
    assert len(config.levels) == 10


@pytest.mark.parametrize("value,expected", [(True, 3), (-1, 1), (100, 99)])
def test_lives(tmp_path: Path, value: object, expected: int) -> None:
    """Invalid lives use defaults or safe bounds."""
    path = tmp_path / "config.json"
    path.write_text(json.dumps({"lives": value}), encoding="utf-8")
    assert load_config(str(path)).lives == expected


def test_score_config_collision(tmp_path: Path) -> None:
    """A score write must never replace the configuration."""
    path = tmp_path / "config.json"
    path.write_text(json.dumps({"highscore_filename": str(path)}),
                    encoding="utf-8")
    with pytest.raises(ConfigError):
        load_config(str(path))
