"""Resultado do pré-diagnóstico no lago (esquema diag): execução, resultado por imóvel, critério e evidência, e as
mudanças entre as duas últimas execuções de cada imóvel (ADR 0017).

    execucao = resultados.Execucao("carteira", organizacao_id=..., carteira_id=...)
    execucao.acrescentar(ficha, imovel_id=..., prioridade=1, ficha_arquivo="fichas/X.html")
    execucao.encerrar()                      # grava tudo de uma vez
    resultados.mudancas(organizacao_id)      # o que mudou desde a execução anterior

A evidência guarda a tabela e o registro de ref que a sustentam, a carga de origem quando o registro a traz, as
medidas da interseção e a geometria da interseção com o polígono usado no critério (o mapa da ficha sem depender das
camadas pesadas): o imóvel, a área de produção ou o resto do imóvel (ADR 0018), registrado em
detalhes_json["geometria_base"].
"""

import json
import logging
import subprocess
import uuid
from datetime import datetime

import pandas as pd
import shapely

from pipeline import config, vetor
from pipeline.armazenamento import cargas, contratos, lago

log = logging.getLogger("pipeline")

# Chave em ficha["evidencias"]: (critério, tabela de ref, coluna que identifica o registro).
EVIDENCIAS = {
    "embargos": ("embargo", "ref.embargo_ibama", "id_embargo"),
    "alertas": ("desmatamento", "ref.alerta_deter", "id_alerta"),
    "prodes": ("desmatamento", "ref.desmatamento_prodes", "uuid"),
    "alertas_resto": ("desmatamento_resto", "ref.alerta_deter", "id_alerta"),
    "prodes_resto": ("desmatamento_resto", "ref.desmatamento_prodes", "uuid"),
    "lista_suja": ("lista_suja", "ref.lista_suja", "chave_registro"),
    "terra_indigena": ("terra_indigena", "ref.terra_indigena", "terrai_codigo"),
    "quilombola": ("quilombola", "ref.territorio_quilombola", "codigo"),
    "unidade_conservacao": ("unidade_conservacao", "ref.unidade_conservacao", "cd_cnuc"),
}
# Evidências cruzadas com a área de produção (quando a ficha a traz) e com o resto do imóvel; as demais, com o CAR.
BASE_AREA_PRODUCAO = ("alertas", "prodes")
BASE_RESTO = ("alertas_resto", "prodes_resto")
CONTAGEM = {"pendência": "n_pendencias", "indício": "n_indicios", "inconclusivo": "n_inconclusivos",
            "não verificado": "n_nao_verificados", "sem ocorrência": "n_sem_ocorrencia"}
MEDIDAS = ("classe", "inter_ha", "fracao_objeto", "fracao_car", "largura_m")
# Organização das execuções de demonstração (CARs públicos, CPF fictício): a única visível a todos no banco. A consulta
# avulsa fica sem organização e não é visível ao papel da aplicação (banco/migracoes/0004).
DEMONSTRACAO = "demonstracao"


def _versao_codigo() -> str | None:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=config.RAIZ, capture_output=True,
                              text=True, timeout=5, check=True).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def _numero(valor):
    return None if valor is None or pd.isna(valor) else float(valor)


def _intersecao(wkt, base_geom) -> str | None:
    if base_geom is None or not isinstance(wkt, str):
        return None
    inter = shapely.intersection(vetor.tornar_valida(shapely.from_wkt(wkt)), base_geom)
    return None if inter.is_empty else shapely.to_wkt(inter, rounding_precision=7)


def _bases(ficha: dict) -> dict:
    """Geometria usada no critério por nome de evidência: {"car"|"area_producao"|"resto": geometria ou None}."""
    car_geom = vetor.tornar_valida(shapely.from_wkt(ficha["geometria_car"])) if ficha.get("geometria_car") else None
    bases = {"car": car_geom}
    if ficha.get("geometria_area_producao"):
        area = vetor.tornar_valida(shapely.from_wkt(ficha["geometria_area_producao"]))
        bases["area_producao"] = area
        bases["resto"] = None if car_geom is None else vetor.tornar_valida(shapely.difference(car_geom, area))
    return bases


def _base_da_evidencia(nome: str, bases: dict) -> str:
    if "area_producao" in bases and nome in BASE_AREA_PRODUCAO:
        return "area_producao"
    if "resto" in bases and nome in BASE_RESTO:
        return "resto"
    return "car"


class Execucao:
    """Uma rodada do pré-diagnóstico. As linhas ficam em memória e vão ao lago de uma vez em encerrar()."""

    def __init__(self, tipo: str, organizacao_id: str | None = None, carteira_id: str | None = None,
                 comando: str | None = None):
        self.id = str(uuid.uuid4())
        self.inicio = datetime.now()
        if tipo == "demonstracao" and organizacao_id is None:
            organizacao_id = DEMONSTRACAO
        self.tipo, self.organizacao_id, self.carteira_id, self.comando = tipo, organizacao_id, carteira_id, comando
        self.ano_mes = f"{self.inicio:%Y-%m}"
        self.resultados, self.criterios, self.evidencias = [], [], []

    def identificar(self, ficha: dict) -> str:
        """Põe em ficha["consulta"] o execucao_id e um resultado_id novo, antes de a ficha ser gravada, para a ficha
        mostrar as chaves com que vai para diag.resultado_imovel. Devolve o resultado_id (passe-o a acrescentar)."""
        resultado_id = str(uuid.uuid4())
        ficha.setdefault("consulta", {}).update(execucao_id=self.id, resultado_id=resultado_id)
        return resultado_id

    def acrescentar(self, ficha: dict, imovel_id: str | None = None, prioridade: int | None = None,
                    ficha_arquivo: str | None = None, resultado_id: str | None = None) -> str:
        """Guarda a ficha (com as evidências ainda em DataFrame, antes de para_json). Devolve o resultado_id.
        `resultado_id`: o de identificar (o que a ficha mostra); sem ele, um novo."""
        resultado_id = resultado_id or str(uuid.uuid4())
        im, res = ficha.get("imovel") or {}, ficha["resultado"]
        contagem = res.get("contagem", {})
        base = {"resultado_id": resultado_id, "organizacao_id": self.organizacao_id, "ano_mes": self.ano_mes}
        self.resultados.append({
            **base, "execucao_id": self.id, "imovel_id": imovel_id, "cod_imovel": im.get("cod_imovel"),
            "uf": im.get("uf"), "cod_municipio": im.get("cod_municipio"), "area_ha": _numero(im.get("area_geom_ha")),
            "situacao": res["situacao"], "resumo": res.get("resumo"), "prioridade": prioridade,
            **{coluna: contagem.get(s, 0) for s, coluna in CONTAGEM.items()},
            "gerado_em": ficha.get("consulta", {}).get("gerado_em") or datetime.now(), "ficha": ficha_arquivo})
        for c in ficha["criterios"]:
            self.criterios.append({**base, **{k: c.get(k) for k in ("chave", "criterio", "criterio_ab_s",
                                                                      "situacao", "evidencia", "encaminhamento",
                                                                      "fonte", "aviso")}})
        bases = _bases(ficha)
        for nome, achados in (ficha.get("evidencias") or {}).items():
            if nome not in EVIDENCIAS or not isinstance(achados, pd.DataFrame) or achados.empty:
                continue
            chave_criterio, tabela, ident = EVIDENCIAS[nome]
            geometria_base = _base_da_evidencia(nome, bases)
            for _, linha in achados.iterrows():
                outros = linha.drop(labels=[ident, "geometria_wkt", "carga_id", *MEDIDAS, "data_imagem"],
                                    errors="ignore")
                detalhes = {**json.loads(outros.to_json(date_format="iso", force_ascii=False)),
                            "geometria_base": geometria_base}
                self.evidencias.append({
                    **base, "evidencia_id": str(uuid.uuid4()), "chave_criterio": chave_criterio, "tabela": tabela,
                    "registro_id": str(linha.get(ident)), "carga_id": linha.get("carga_id"),
                    "classe": linha.get("classe"), **{m: _numero(linha.get(m)) for m in MEDIDAS if m != "classe"},
                    "data_imagem": linha.get("data_imagem"),
                    "detalhes_json": json.dumps(detalhes, ensure_ascii=False),
                    "geometria_wkt": _intersecao(linha.get("geometria_wkt"), bases.get(geometria_base))})
        return resultado_id

    def encerrar(self) -> dict:
        """Grava a execução, as cargas em uso e as linhas acumuladas em diag."""
        carga_id = f"pipeline:{self.inicio:%Y%m%dT%H%M%S}"
        execucao = {"execucao_id": self.id, "organizacao_id": self.organizacao_id, "tipo": self.tipo,
                    "carteira_id": self.carteira_id, "iniciada_em": self.inicio, "terminada_em": datetime.now(),
                    "comando": self.comando, "versao_codigo": _versao_codigo(), "ano_mes": self.ano_mes}
        fontes = [f["fonte"] for f in contratos.catalogo_fontes() if f.get("acesso") == "lote"]
        em_uso = [{"execucao_id": self.id, "fonte": f, "carga_id": (cargas.ultima(f) or {}).get("carga_id")}
                  for f in fontes]
        resumo = {}
        for tabela, linhas in (("diag.execucao", [execucao]), ("diag.execucao_carga", em_uso),
                               ("diag.resultado_imovel", self.resultados), ("diag.criterio", self.criterios),
                               ("diag.evidencia", self.evidencias)):
            if linhas:
                resumo[tabela] = lago.gravar(tabela, lago.quadro(tabela, linhas), carga_id=carga_id,
                                             momento=self.inicio)["inseridos"]
        log.info("[diag] execução %s (%s): %d imóvel(is), %d critério(s), %d evidência(s)", self.id, self.tipo,
                 len(self.resultados), len(self.criterios), len(self.evidencias))
        return resumo


def _pares(organizacao_id: str | None, cod_imoveis=None) -> tuple[pd.DataFrame | None, pd.DataFrame | None]:
    """Resultados das duas últimas execuções de cada imóvel da organização que tem pelo menos duas (coluna `ordem`:
    anterior/atual) e os critérios do lago. `cod_imoveis` restringe aos imóveis informados (ex.: a carteira atual).
    O mesmo CAR em duas linhas da planilha dá dois resultados na mesma execução: vale só o último de cada execução,
    para a execução nunca se comparar consigo mesma."""
    res, crit = lago.ler_ou_none("diag.resultado_imovel"), lago.ler_ou_none("diag.criterio")
    if res is None or crit is None:
        return None, crit
    mesma_org = res["organizacao_id"].isna() if organizacao_id is None else res["organizacao_id"] == organizacao_id
    res = res[mesma_org & res["cod_imovel"].notna()]
    if cod_imoveis is not None:
        res = res[res["cod_imovel"].isin(list(cod_imoveis))]
    res = res.sort_values("gerado_em", kind="stable").groupby(["cod_imovel", "execucao_id"]).tail(1)
    ultimos = res.groupby("cod_imovel").tail(2)
    pares = ultimos.groupby("cod_imovel").filter(lambda g: len(g) == 2)
    if pares.empty:
        return None, crit
    return pares.assign(ordem=pares.groupby("cod_imovel").cumcount().map({0: "anterior", 1: "atual"})), crit


def anteriores(organizacao_id: str | None = DEMONSTRACAO, cod_imoveis=None) -> pd.Series:
    """Data da execução anterior de cada imóvel da organização que já tem duas execuções (índice: cod_imovel)."""
    pares, _ = _pares(organizacao_id, cod_imoveis)
    if pares is None:
        return pd.Series(dtype="datetime64[ns]", name="gerado_em_anterior")
    anterior = pares[pares["ordem"] == "anterior"]
    return pd.Series(anterior["gerado_em"].values, index=anterior["cod_imovel"].values, name="gerado_em_anterior")


def ha_execucao_anterior(organizacao_id: str | None, execucao_id: str | None = None, tipo: str = "carteira") -> bool:
    """A organização já tinha alguma execução do `tipo` gravada além de `execucao_id`?"""
    execucoes = lago.ler_ou_none("diag.execucao")
    if execucoes is None:
        return False
    mesma_org = (execucoes["organizacao_id"].isna() if organizacao_id is None
                 else execucoes["organizacao_id"] == organizacao_id)
    return bool((mesma_org & (execucoes["tipo"] == tipo) & (execucoes["execucao_id"] != execucao_id)).any())


def mudancas(organizacao_id: str | None = DEMONSTRACAO, cod_imoveis=None) -> pd.DataFrame:
    """Critérios cuja situação mudou entre as duas últimas execuções de cada imóvel da organização (padrão: a
    demonstração; None: as consultas avulsas, sem organização). Critério que apareceu ou sumiu também conta.
    `cod_imoveis` restringe a comparação a esses imóveis (a carteira atual)."""
    colunas = ["cod_imovel", "chave", "criterio", "situacao_anterior", "situacao_atual", "gerado_em_anterior",
               "gerado_em_atual", "evidencia_atual"]
    pares, crit = _pares(organizacao_id, cod_imoveis)
    if pares is None or crit is None:
        return pd.DataFrame(columns=colunas)
    crit = crit.merge(pares[["resultado_id", "cod_imovel", "gerado_em", "ordem"]], on="resultado_id")
    largo = crit.pivot_table(index=["cod_imovel", "chave"], columns="ordem",
                             values=["situacao", "gerado_em", "evidencia", "criterio"], aggfunc="first")
    largo.columns = [f"{v}_{o}" for v, o in largo.columns]
    largo = largo.reset_index()
    for c in ("situacao_anterior", "situacao_atual"):
        if c not in largo:
            largo[c] = None
    mudou = largo["situacao_anterior"].fillna("—") != largo["situacao_atual"].fillna("—")
    largo["criterio"] = largo.get("criterio_atual", pd.Series(dtype=object)).fillna(
        largo.get("criterio_anterior", pd.Series(dtype=object)))
    # As datas de cada execução valem para todos os critérios do imóvel.
    datas = pares.pivot(index="cod_imovel", columns="ordem", values="gerado_em")
    largo["gerado_em_anterior"] = largo["cod_imovel"].map(datas["anterior"])
    largo["gerado_em_atual"] = largo["cod_imovel"].map(datas["atual"])
    return largo.loc[mudou].reindex(columns=colunas).reset_index(drop=True)
