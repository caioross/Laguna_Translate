"""Whisper carrega sem rede quando o modelo ja esta no disco (promessa 100% local)."""

from __future__ import annotations

import laguna_pipeline


class _Fake:
    chamadas: list = []

    def __init__(self, nome, **kw):
        _Fake.chamadas.append(kw.get("local_files_only", False))
        if kw.get("local_files_only") and not _Fake.tem_no_disco:
            raise FileNotFoundError("nao esta no cache")


def test_ja_baixado_nao_vai_a_rede():
    _Fake.chamadas, _Fake.tem_no_disco = [], True
    laguna_pipeline._carrega_whisper(_Fake, "small", "cpu", "int8")
    assert _Fake.chamadas == [True]


def test_primeiro_uso_baixa_uma_vez():
    _Fake.chamadas, _Fake.tem_no_disco = [], False
    laguna_pipeline._carrega_whisper(_Fake, "small", "cpu", "int8")
    assert _Fake.chamadas == [True, False]
