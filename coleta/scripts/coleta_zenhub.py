"""Coleta sprints, pontos, backlog e histórico de pipelines do Zenhub (fonte opcional)."""

from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from scripts import alertas  # noqa: E402
from src.zenhub import coleta  # noqa: E402
from src.zenhub.client import ZenhubAuthError, ZenhubClient, ZenhubError, carregar_env  # noqa: E402


def executar(pasta: Path = coleta.PASTA, log=print) -> Path:
    carregar_env(RAIZ / ".env")
    cliente = ZenhubClient.do_ambiente()
    anterior, nome_anterior = coleta.ultimo_snapshot(pasta)
    snapshot = coleta.coletar(cliente, datetime.now(timezone.utc), log=log, anterior=anterior)
    destino = coleta.salvar_snapshot(snapshot, pasta)
    log(f"{'Snapshot idêntico ao anterior' if destino.name == nome_anterior else 'Gravado'} {destino.name}")
    for aviso in snapshot["avisos"]:
        alertas.aviso("Zenhub", aviso)
    return destino


def main() -> int:
    try:
        executar()
    except ZenhubAuthError as erro:
        print(f"Erro de autenticação: {erro}", file=sys.stderr)
        return 2
    except ZenhubError as erro:
        print(f"Erro ao consultar o Zenhub: {erro}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
