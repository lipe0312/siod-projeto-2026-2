"""Evidência rastreável (issue #56): frações e uuids do PRODES no alerta confirmado e geometria recortada pelo
polígono usado no critério (imóvel, área de produção ou resto do imóvel)."""

import json

import pandas as pd
import shapely

from pipeline import prediagnostico, resultados, vetor
from pipeline.armazenamento import lago
from pipeline.fontes import inpe_prodes
from conftest import CPF_VALIDO
from test_area_producao import DADOS, _area
from test_evidencia_relatorio_final import _script, _sem_documento_em_claro
from test_prediagnostico import CAR, DENTRO, X0, Y0, alertas, car, embargos, hash_doc, lista_suja, prodes

QUASE_TODO_O_CAR = shapely.box(X0 + 0.0001, Y0 + 0.0001, X0 + 0.0099, Y0 + 0.0099)


def _evidencias(ficha) -> pd.DataFrame:
    execucao = resultados.Execucao("demonstracao")
    execucao.acrescentar(ficha)
    execucao.encerrar()
    ev = lago.ler("diag.evidencia")
    return ev.assign(detalhes=ev["detalhes_json"].map(json.loads))


def _situacoes(ficha) -> dict:
    return {c["chave"]: c["situacao"] for c in ficha["criterios"]}


def test_confirmar_alertas_devolve_uuids_posteriores_e_vazio_sem_coluna_uuid():
    prd = prodes(("p-depois", DENTRO, 2024, "2024-07-20"), ("p-antes", DENTRO, 2021, "2021-07-20"))
    alt = alertas(("a1", DENTRO, "2023-09-01"))
    linha = inpe_prodes.confirmar_alertas(alt, prd, ultimo_ano=2025).iloc[0]
    assert linha["uuids_prodes_posterior"] == "p-depois"
    assert linha["fracao_prodes_posterior"] > 0.99 and linha["fracao_prodes_anterior"] > 0.99
    sem_uuid = inpe_prodes.confirmar_alertas(alt, prd.drop(columns="uuid"), ultimo_ano=2025).iloc[0]
    assert sem_uuid["uuids_prodes_posterior"] == "" and sem_uuid["situacao"] == linha["situacao"] == "confirmado"


def test_evidencia_do_alerta_confirmado_guarda_fracoes_e_uuids_do_prodes():
    ficha = prediagnostico.diagnosticar(car(), embargos(), alertas(("a1", DENTRO, "2023-09-01")), lista_suja(),
                                        prodes(("p1", DENTRO, 2024, "2024-07-20")), ultimo_ano_prodes=2025)
    ev = _evidencias(ficha)
    alerta = ev[ev["tabela"] == "ref.alerta_deter"].iloc[0]
    d = alerta["detalhes"]
    assert d["situacao_prodes"] == "confirmado" and d["uuids_prodes_posterior"] == "p1"
    assert d["fracao_prodes_posterior"] > 0.99 and d["fracao_prodes_anterior"] == 0
    assert d["geometria_base"] == "car"
    assert _situacoes(ficha)["desmatamento"] == "pendência"


def test_alerta_com_prodes_indisponivel_e_caso_vazio_mantem_as_colunas():
    alt = alertas(("a1", DENTRO, "2023-09-01"))
    indisponivel = prediagnostico.alertas_do_imovel(car(), CAR, alt, prodes(), None)
    assert indisponivel["situacao_prodes"].tolist() == ["PRODES indisponível"]
    assert indisponivel["fracao_prodes_posterior"].isna().all() and indisponivel["uuids_prodes_posterior"].eq("").all()
    vazio = prediagnostico.alertas_do_imovel(car(), CAR, alertas(), prodes(), 2025)
    assert vazio.empty and {"fracao_prodes_posterior", "fracao_prodes_anterior",
                            "uuids_prodes_posterior"} <= set(vazio.columns)


def test_evidencia_com_talhao_grava_a_geometria_da_area_de_producao_e_a_do_resto():
    talhao, _ = vetor.ler_area_producao(DADOS / "talhao.kml")
    args = (car(), embargos(), alertas(("a1", QUASE_TODO_O_CAR, "2024-06-01")), lista_suja(), prodes())
    sem_area = prediagnostico.diagnosticar(*args, ultimo_ano_prodes=2025)
    com_area = prediagnostico.diagnosticar(*args, ultimo_ano_prodes=2025, area_producao=_area(talhao))
    antes = _situacoes(com_area)
    ev = _evidencias(com_area)
    assert _situacoes(com_area) == antes  # gravar a evidência não muda estado nenhum
    por_base = {(r.chave_criterio, r.detalhes["geometria_base"]): shapely.from_wkt(r.geometria_wkt)
                for r in ev.itertuples()}
    alerta = shapely.from_wkt(alertas(("a1", QUASE_TODO_O_CAR, "2024-06-01"))["geometria_wkt"].iloc[0])
    area = vetor.tornar_valida(talhao)
    no_talhao = por_base[("desmatamento", "area_producao")]
    assert no_talhao.symmetric_difference(alerta.intersection(area)).area < 1e-12
    assert no_talhao.area < alerta.intersection(CAR).area * 0.9  # não é a interseção com o CAR inteiro
    no_resto = por_base[("desmatamento_resto", "resto")]
    assert no_resto.symmetric_difference(alerta.intersection(CAR.difference(area))).area < 1e-12
    assert set(por_base) == {("desmatamento", "area_producao"), ("desmatamento_resto", "resto")}
    # Sem talhão a evidência continua recortada pelo imóvel.
    ev_car = _evidencias(sem_area)
    ultima = ev_car[ev_car["detalhes"].map(lambda d: d["geometria_base"]) == "car"]
    assert len(ultima) == 1
    assert shapely.from_wkt(ultima["geometria_wkt"].iloc[0]).symmetric_difference(
        alerta.intersection(CAR)).area < 1e-12


def test_script_de_rastreabilidade_mostra_a_cadeia_sem_documento(tmp_path):
    script = _script("04_rastreabilidade.py")
    assert "Nenhuma execução de demonstração" in script.gerar()
    ficha = prediagnostico.diagnosticar(car(), embargos(("e1", DENTRO, None, CPF_VALIDO)),
                                        alertas(("a1", DENTRO, "2023-09-01")), lista_suja(),
                                        prodes(("p1", DENTRO, 2024, "2024-07-20")), hash_doc(CPF_VALIDO),
                                        ultimo_ano_prodes=2025)
    execucao = resultados.Execucao("demonstracao", comando="teste")
    execucao.acrescentar(ficha, ficha_arquivo="x.html")
    execucao.encerrar()
    script.main(tmp_path)
    texto = (tmp_path / "rastreabilidade.md").read_text(encoding="utf-8")
    assert "## Embargo IBAMA" in texto and "## Alerta DETER confirmado pelo PRODES" in texto
    assert "`uuids_prodes_posterior` | p1" in texto and "`geometria_base` | car" in texto
    assert "Lacuna desta execução" not in texto
    assert _sem_documento_em_claro(texto) and hash_doc(CPF_VALIDO) not in texto


# Issue #60: a ficha gravada traz execucao_id e resultado_id; o alerta guarda os uuids do PRODES anterior; o script
# avisa quando o registro de origem foi recarregado.

def _ids_da_ficha(caminho) -> tuple:
    c = json.loads(caminho.read_text(encoding="utf-8"))["consulta"]
    return c["execucao_id"], c["resultado_id"]


def _ficha_sintetica():
    ficha = prediagnostico.diagnosticar(car(), embargos(), alertas(("a1", DENTRO, "2023-09-01")), lista_suja(),
                                        prodes(("p1", DENTRO, 2024, "2024-07-20")), ultimo_ano_prodes=2025)
    return {"consulta": {"gerado_em": "2026-12-01 10:00:00", "prodes": {}, "documento_informado": False}, **ficha,
            "procedencia": []}


def test_ficha_da_carteira_traz_execucao_e_resultado_iguais_aos_do_lago(tmp_path):
    from pipeline import carteira

    execucao = resultados.Execucao("carteira", "org-teste")
    df = pd.DataFrame([{"id_produtor": "A", "cod_car": "MG-1"}])
    carteira.processar(df, tmp_path, consultar=lambda *a, **k: _ficha_sintetica(), execucao=execucao)
    execucao.encerrar()
    res = lago.ler("diag.resultado_imovel")
    assert len(res) == 1
    (json_ficha,) = (tmp_path / "fichas").glob("*.json")
    assert _ids_da_ficha(json_ficha) == (res["execucao_id"].iloc[0], res["resultado_id"].iloc[0]) == \
        (execucao.id, res["resultado_id"].iloc[0])
    assert res["resultado_id"].iloc[0] in lago.ler("diag.criterio")["resultado_id"].tolist()


def test_fichas_da_demo_e_da_avulsa_trazem_execucao_e_resultado_iguais_aos_do_lago(tmp_path, monkeypatch):
    from pipeline import config, ficha_html

    original = prediagnostico.escrever
    monkeypatch.setattr(prediagnostico, "escrever", lambda ficha, *a, **k: original(ficha, tmp_path))
    monkeypatch.setattr(prediagnostico, "executar", lambda *a, **k: _ficha_sintetica())
    monkeypatch.setattr(config, "PREDIAGNOSTICO", tmp_path)
    monkeypatch.setattr(config, "CARS_DEMONSTRACAO", {"MG-1": "caso"})
    monkeypatch.setattr(ficha_html, "indice", lambda *a, **k: "")
    prediagnostico.demonstracao(baixar_prodes=False)
    (demo,) = tmp_path.glob("*.json")
    res = lago.ler("diag.resultado_imovel")
    ids_demo = _ids_da_ficha(demo)
    assert ids_demo == (res["execucao_id"].iloc[0], res["resultado_id"].iloc[0])
    demo.unlink()
    assert prediagnostico.main(["--car", "MG-1"]) == 0
    (avulsa,) = tmp_path.glob("*.json")
    res = lago.ler("diag.resultado_imovel")
    assert len(res) == 2
    assert set(zip(res["execucao_id"], res["resultado_id"])) == {ids_demo, _ids_da_ficha(avulsa)}


def test_tela_da_ficha_mostra_execucao_e_resultado():
    from console.telas import ficha as tela

    ficha = prediagnostico.para_json(_ficha_sintetica())  # a tela lê o JSON gravado
    ficha["consulta"].update(execucao_id="ex-123", resultado_id="res-456")
    html = tela._rastreabilidade(ficha, "x")
    assert "ex-123" in html and "res-456" in html and "não vem na ficha" not in html
    del ficha["consulta"]["resultado_id"]
    assert "o número do resultado não vem nesta ficha" in tela._rastreabilidade(ficha, "x")


def test_alerta_ja_suprimido_antes_guarda_os_uuids_do_prodes_anterior():
    prd = prodes(("p-antes", DENTRO, 2021, "2021-07-20"))
    linha = inpe_prodes.confirmar_alertas(alertas(("a1", DENTRO, "2023-09-01")), prd, ultimo_ano=2025).iloc[0]
    assert linha["situacao"] == "já suprimido antes"
    assert (linha["uuids_prodes_anterior"], linha["uuids_prodes_posterior"]) == ("p-antes", "")
    ficha = prediagnostico.diagnosticar(car(), embargos(), alertas(("a1", DENTRO, "2023-09-01")), lista_suja(),
                                        prd, ultimo_ano_prodes=2025)
    antes = _situacoes(ficha)
    d = _evidencias(ficha).query("tabela == 'ref.alerta_deter'").iloc[0]["detalhes"]
    assert d["situacao_prodes"] == "já suprimido antes" and d["uuids_prodes_anterior"] == "p-antes"
    assert _situacoes(ficha) == antes
    vazio = prediagnostico.alertas_do_imovel(car(), CAR, alertas(), prodes(), 2025)
    indisponivel = prediagnostico.alertas_do_imovel(car(), CAR, alertas(("a1", DENTRO, "2023-09-01")), prodes(), None)
    assert "uuids_prodes_anterior" in vazio.columns and indisponivel["uuids_prodes_anterior"].eq("").all()


def test_script_avisa_quando_o_registro_de_origem_e_de_outra_carga(tmp_path, monkeypatch):
    script = _script("04_rastreabilidade.py")
    assert script.aviso_de_carga({"carga_id": "c1"}, "c1") is None
    assert script.aviso_de_carga(None, "c1") is None
    assert script.RECARREGADO in script.aviso_de_carga({"carga_id": "c2"}, "c1")
    ficha = prediagnostico.diagnosticar(car(), embargos(("e1", DENTRO, None, CPF_VALIDO)), alertas(), lista_suja(),
                                        prodes(), hash_doc(CPF_VALIDO), ultimo_ano_prodes=2025)
    ficha["evidencias"]["embargos"] = ficha["evidencias"]["embargos"].assign(carga_id="ibama:usada")
    execucao = resultados.Execucao("demonstracao", comando="teste")
    execucao.acrescentar(ficha, ficha_arquivo="x.html")
    execucao.encerrar()
    monkeypatch.setattr(script, "registro_ref", lambda *a, **k: {"id_embargo": "e1", "carga_id": "ibama:nova"})
    texto = script.gerar(tmp_path)
    assert "registro recarregado: versão diferente da usada" in texto and "`ibama:nova`" in texto
    assert "`largura_m`" in texto and "não encontrada" in texto  # sem ficha em disco, diz que não conferiu
    assert _sem_documento_em_claro(texto) and hash_doc(CPF_VALIDO) not in texto
