import importlib.util
from pathlib import Path

from pipeline import config, cruzamento, cobertura
from pipeline.fontes import ab_s

SCRIPT = Path(__file__).resolve().parents[1] / "docs/evidencias/relatorio-final/03_matriz_cobertura.py"


def test_todo_criterio_do_ab_s_esta_na_matriz():
    assert {c.n for c in cobertura.MATRIZ if c.n} == set(ab_s.CRITERIOS["n"])
    assert sum(c.n is None for c in cobertura.MATRIZ) == 1  # linha EUDR


def test_nao_verificado_tem_motivo():
    nao = [c for c in cobertura.MATRIZ if c.situacao == cobertura.NAO_VERIFICADO]
    assert {c.n for c in nao} == {1, 2, 8}
    assert all(len(c.condicao.strip()) > 10 for c in nao)


def test_condicao_usa_limiares_reais():
    texto = " ".join(c.condicao for c in cobertura.MATRIZ)
    assert f"{cruzamento.LIMIAR_PRINCIPAL:.2f}".replace(".", ",") in texto
    assert f"{cruzamento.LIMIAR_TANGENTE:.2f}".replace(".", ",") in texto
    assert f"{cruzamento.LIMIAR_LARGURA_M} m" in texto
    assert "31/12/2020" in texto and config.DATA_CORTE_EUDR == "2020-12-31"
    assert f"{config.PRODES_LIMIAR_CONFIRMACAO:.0%}" in texto


def test_data_ausente_e_texto_explicito():
    linhas = cobertura.linhas({})
    assert any(l[-1] == "não disponível localmente" for l in linhas)
    com = cobertura.linhas({"ibama_embargos": "03/11/2026"})
    assert any(l[-1] == "03/11/2026" for l in com)


def test_script_gera_md_e_tex(tmp_path):
    spec = importlib.util.spec_from_file_location("matriz03", SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    linhas = cobertura.linhas({})
    assert m.markdown(linhas).count("\n| ") >= 10
    t = m.tex(linhas)
    assert r"\toprule" in t and r"\bottomrule" in t and "tabularx" in t
