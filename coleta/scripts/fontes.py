"""Escreve no $GITHUB_OUTPUT quais fontes opcionais estão ligadas em coleta.yml."""

from __future__ import annotations

import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

import config  # noqa: E402


def saidas() -> list[str]:
    linhas = [f"{nome}={'true' if ativo else 'false'}" for nome, ativo in config.FONTES.items()]
    return linhas + [f"zenhub_workspace={config.ZENHUB_WORKSPACE}"]


def main() -> int:
    texto = "\n".join(saidas()) + "\n"
    destino = os.environ.get("GITHUB_OUTPUT")
    if destino:
        with open(destino, "a", encoding="utf-8") as f:
            f.write(texto)
    print(texto, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
