"""Evidências do relatório final (docs/evidencias/relatorio-final): todos os casos esperado × observado conferem, os
três tipos de caso estão cobertos e nenhum documento sai em claro. Sem rede."""

import importlib.util
from pathlib import Path

import pandas as pd

from conftest import CPF_VALIDO
from pipeline.documentos import somente_digitos

PASTA = Path(__file__).resolve().parents[1] / "docs" / "evidencias" / "relatorio-final"


def _script(nome):
    spec = importlib.util.spec_from_file_location(nome.removesuffix(".py"), PASTA / nome)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def _sem_documento_em_claro(texto):
    return CPF_VALIDO not in texto and somente_digitos(pd.Series([CPF_VALIDO])).iloc[0] not in texto


def test_esperado_x_observado_todos_conferem_e_cobrem_os_tres_tipos(tmp_path):
    script = _script("01_esperado_x_observado.py")
    linhas = script.rodar()
    erros = [(l["caso"], l["esperado"], l["observado"]) for l in linhas if not l["confere"]]
    assert not erros
    por_categoria = pd.Series([l["categoria"] for l in linhas]).value_counts()
    assert por_categoria[script.COM_INDICIO] >= 3 and por_categoria[script.SEM_INDICIO] >= 2
    assert por_categoria[script.INCONCLUSIVO] >= 3
    assert all(l["observado"].startswith("inconclusivo") for l in linhas if l["categoria"] == script.INCONCLUSIVO)
    caminhos = script.gravar(linhas, tmp_path)
    md, tex = caminhos["md"].read_text(encoding="utf-8"), caminhos["tex"].read_text(encoding="utf-8")
    assert f"{len(linhas)} de {len(linhas)} conferem" in md and r"\toprule" in tex and r"\bottomrule" in tex
    assert _sem_documento_em_claro(md) and _sem_documento_em_claro(tex)


def test_perimetro_x_talhao_separa_o_talhao_do_resto_do_imovel_e_avisa_area_fora(tmp_path):
    script = _script("02_perimetro_x_talhao.py")
    linhas, extra = script.rodar()
    assert all(l["confere"] for l in linhas)
    sem, talhao, metade = linhas
    assert sem["alertas_cruzados"] == "A1, A2" and sem["aviso"] is None
    assert (talhao["alertas_cruzados"], talhao["alertas_resto"]) == ("A2", "A1")
    assert talhao["fracao_fora_do_car"] == 0 and 0 < talhao["fracao_do_car"] < 1
    assert metade["fracao_fora_do_car"] == 0.5 and metade["aviso"].startswith("50% da área de produção fora")
    caminhos = script.gravar(linhas, extra, tmp_path)
    assert caminhos["png"].read_bytes()[:8] == b"\x89PNG\r\n\x1a\n" and r"\toprule" in caminhos["tex"].read_text()
