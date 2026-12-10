"""Read and write the metadata header at the top of every solution.py."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Dict

FIELDS = ("Status", "Pattern", "Time", "Space", "Solved")
STATUSES = ("todo", "solved", "revisit")
_LINE = re.compile(rf"^({'|'.join(FIELDS)}):[ \t]*(.*?)[ \t]*$", re.MULTILINE)


def read_meta(path: Path) -> Dict[str, str]:
    """{'status': 'solved', 'pattern': 'Two pointers', ...}; '-' means empty."""
    text = Path(path).read_text(encoding="utf-8")
    header = text.split('"""', 2)[1] if text.count('"""') >= 2 else ""
    meta = {k.lower(): "" for k in FIELDS}
    for key, value in _LINE.findall(header):
        meta[key.lower()] = "" if value in ("", "-") else value
    meta["status"] = (meta["status"].split() or ["todo"])[0].lower()
    if meta["status"] not in STATUSES:
        raise ValueError(f"{path}: Status must be one of {STATUSES}, got {meta['status']!r}")
    return meta


def write_field(path: Path, field: str, value: str) -> None:
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(rf"^({field}:[ \t]*).*$", re.MULTILINE)
    path.write_text(pattern.sub(lambda m: m.group(1) + value, text, count=1), encoding="utf-8")
