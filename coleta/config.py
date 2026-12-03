"""Configuração da coleta, lida de ``coleta.yml`` na raiz do repositório (ou de ``COLETA_CONFIG``)."""

from __future__ import annotations

import os
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent
ARQUIVO = Path(os.environ.get("COLETA_CONFIG") or RAIZ.parent / "coleta.yml")
_c = yaml.safe_load(ARQUIVO.read_text(encoding="utf-8")) or {}
_sonar = _c.get("sonar") or {}
_semestre = _c.get("semestre") or {}
_fontes = _c.get("fontes") or {}

GITHUB_ORG: str = _c["organizacao"]
PREFIXO_REPOS_PROJETO: str = _c["prefixo_repositorios"]
GITHUB_REPOS: list[str] = [PREFIXO_REPOS_PROJETO + nome for nome in _c["repositorios"]]

SONAR_URL: str = _sonar.get("url", "https://sonarcloud.io")
SONAR_ORGANIZACAO: str = _sonar.get("organizacao", GITHUB_ORG)
SONAR_BRANCH: str = _sonar.get("branch", "develop")
SONAR_PROJETOS: list[str] = [f"{SONAR_ORGANIZACAO}_{repo}" for repo in GITHUB_REPOS]
SONAR_BUSCA: str = PREFIXO_REPOS_PROJETO.rstrip("-")

INICIO_SEMESTRE: str = str(_semestre.get("inicio", ""))
RELEASES: dict[str, str] = {k: str(v) for k, v in (_semestre.get("releases") or {}).items()}

FONTES: dict[str, bool] = {nome: bool((_fontes.get(nome) or {}).get("ativo")) for nome in ("zenhub", "github")}
ZENHUB_WORKSPACE: str = str((_fontes.get("zenhub") or {}).get("workspace") or "")
