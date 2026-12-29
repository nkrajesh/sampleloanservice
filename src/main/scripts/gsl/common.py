"""Shared helpers for the GSL review scripts."""
from __future__ import annotations

import datetime as _dt
import json
import os
import re
from pathlib import Path
from typing import Any

import yaml

FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)


def load_config(base_dir: Path) -> dict[str, Any]:
    with open(base_dir / ".github" / "gsl" / "config.yml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_json(path: Path) -> Any:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=str)


def _stringify_dates(value: Any) -> Any:
    """PyYAML turns 2026-12-29 into a date object; the JSON schema expects strings."""
    if isinstance(value, (_dt.date, _dt.datetime)):
        return value.isoformat()
    if isinstance(value, dict):
        return {k: _stringify_dates(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_stringify_dates(v) for v in value]
    return value


def split_front_matter(text: str) -> tuple[dict[str, Any] | None, str, int]:
    """Return (front_matter, body, body_start_line). front_matter is None if absent/invalid."""
    m = FRONT_MATTER_RE.match(text)
    if not m:
        return None, text, 1
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        fm = None
    body_start_line = text[: m.end()].count("\n") + 1
    return (_stringify_dates(fm) if isinstance(fm, dict) else fm), text[m.end():], body_start_line


def read_skill_version(skill_path: Path) -> str:
    fm, _, _ = split_front_matter(skill_path.read_text(encoding="utf-8"))
    return str((fm or {}).get("version", "unknown"))


def gh_output(name: str, value: str) -> None:
    """Write a step output when running in GitHub Actions."""
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"{name}={value}\n")


def number_lines(text: str) -> str:
    return "\n".join(f"{i:>5}| {line}" for i, line in enumerate(text.splitlines(), start=1))
