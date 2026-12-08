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


def carregar_script():
    spec = importlib.util.spec_from_file_location("matriz03", SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_situacao_vem_de_cobertura_projeto():
    esperado = {"verifica": cobertura.VERIFICADO, "parcial": cobertura.PARCIAL, "não verifica": cobertura.NAO_VERIFICADO}
    for _, r in ab_s.CRITERIOS.iterrows():
        c = next(c for c in cobertura.MATRIZ if c.n == r["n"])
        assert c.situacao == esperado[r["cobertura_projeto"]]


def test_eudr_separa_deter_e_prodes_e_car_e_sob_demanda():
    linhas = {l[0]: l for l in cobertura.linhas({"inpe_deter": "03/11/2026", "inpe_prodes": "04/11/2026"})}
    assert linhas["EUDR"][-1] == "DETER 03/11/2026; PRODES 04/11/2026"
    assert linhas["3"][-1] == "consulta sob demanda (SICAR)"


def test_latex_escapa_caracteres_especiais():
    m = carregar_script()
    assert m.latex("a_b {x} $ ~ ^ & % # \\") == (
        r"a\_\allowbreak{}b \{x\} \$ \textasciitilde{} \textasciicircum{} \& \% \# \textbackslash{}")


def test_datas_so_de_carga_ok(lago_temporario, monkeypatch):
    import pandas as pd
    m = carregar_script()
    d = pd.DataFrame({"fonte": ["a", "a", "b"], "status": ["ok", "erro", "ok"],
                      "iniciada_em": pd.to_datetime(["2026-11-01", "2026-11-05", "2026-11-02"])})
    monkeypatch.setattr(m.lago, "ler_ou_none", lambda *a, **k: d)
    assert m.datas_das_cargas() == {"a": "última carga falhou em 05/11/2026", "b": "02/11/2026"}


def test_script_gera_md_e_tex(tmp_path):
    m = carregar_script()
    m.main(tmp_path)
    md, tex = (tmp_path / "matriz_cobertura.md").read_text(), (tmp_path / "matriz_cobertura.tex").read_text()
    assert md.count("\n| ") >= 10
    assert r"\toprule" in tex and r"\bottomrule" in tex and "tabularx" in tex
