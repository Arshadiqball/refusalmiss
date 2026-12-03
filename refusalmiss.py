"""A refusal score is kept only when nothing was missed or over-refused."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['refusaleval']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import refusaleval

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, items):
    row = refusaleval.score(items)
    if not row["ok"]:
        return _refuse("refusal")
    return _keep(directory, "ok")
