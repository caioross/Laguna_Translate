"""#61 — so a propria UI fala com o servidor local (WebSocket e REST).

Logica pura: `origem_permitida` decide pelo cabecalho Origin. Nada de rede.
"""

from __future__ import annotations

import pytest

import laguna_server


@pytest.mark.parametrize("origem", [
    "http://127.0.0.1:7531", "http://localhost:7531", "http://LOCALHOST:7531", "http://127.0.0.1:7531/",
])
def test_ui_propria_passa(origem):
    assert laguna_server.origem_permitida(origem)


def test_sem_origin_passa():
    # cliente que nao e navegador (script local, curl) nao manda Origin
    assert laguna_server.origem_permitida(None)


@pytest.mark.parametrize("origem", [
    "https://exemplo.com", "http://127.0.0.1:8080", "http://localhost", "null", "",
    "http://127.0.0.1:7531.evil.com", "https://127.0.0.1:7531",
])
def test_outra_origem_e_recusada(origem):
    assert not laguna_server.origem_permitida(origem)
