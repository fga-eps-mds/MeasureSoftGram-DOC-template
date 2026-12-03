from __future__ import annotations

import json
from pathlib import Path

import config

ORG = config.GITHUB_ORG
PASTA_API = Path(__file__).resolve().parents[2] / "data" / "sonar"


def ultimo_snapshot(pasta: Path = PASTA_API) -> tuple[dict | None, str]:
    arquivos = sorted(Path(pasta).glob("sonar-*.json")) if Path(pasta).exists() else []
    for arq in reversed(arquivos):
        try:
            return json.loads(arq.read_text(encoding="utf-8")), arq.name
        except (json.JSONDecodeError, OSError):
            continue
    return None, ""
