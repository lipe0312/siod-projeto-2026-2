"""Matriz de cobertura dos critérios do AB+S: uma estrutura por critério, fonte única para os documentos.

Os números (limiares, corte) vêm de config.py e cruzamento.py. Os critérios do AB+S (número e nome) vêm de
pipeline.fontes.ab_s.CRITERIOS; aqui entram a fonte, a versão, a geometria e a condição de sinalização. Módulo puro:
não lê o lago (a data da carga é buscada pelo script de evidência, pelo nome em `fonte_lago`).
"""

from dataclasses import dataclass

from pipeline import config, cruzamento
from pipeline.fontes import ab_s

VERIFICADO, PARCIAL, NAO_VERIFICADO = "verificado", "parcial", "não verificado"


def _pct(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def _fracoes() -> str:
    return (f"CAR principal se fração do objeto no CAR ≥ {_pct(cruzamento.LIMIAR_PRINCIPAL)}; tangente se "
            f"< {_pct(cruzamento.LIMIAR_TANGENTE)} e largura < {cruzamento.LIMIAR_LARGURA_M} m")


@dataclass(frozen=True)
class Criterio:
    n: int | None            # número no AB+S; None para o critério extra (EUDR)
    nome: str
    situacao: str            # verificado | parcial | não verificado
    fonte: str
    camada: str              # URL ou camada consultada
    versao: str              # como a versão e a data são obtidas
    geometria: str
    condicao: str            # condição de sinalização (ou motivo, se não verificado)
    fonte_lago: str | None = None   # nome da fonte em meta.carga, para a data da carga


def _nome(n: int) -> str:
    return str(ab_s.CRITERIOS.loc[ab_s.CRITERIOS["n"] == n, "criterio_ab_s"].iloc[0])


def _motivo(n: int) -> str:
    return str(ab_s.CRITERIOS.loc[ab_s.CRITERIOS["n"] == n, "observacao"].iloc[0])


NA = "não se aplica"

MATRIZ: tuple[Criterio, ...] = (
    Criterio(1, _nome(1), NAO_VERIFICADO, "INCRA (SNCR)", NA, NA, NA,
             "Motivo: consulta pública do SNCR com hCaptcha, sem a situação cadastral; o CCIR trazido pelo produtor supre"),
    Criterio(2, _nome(2), NAO_VERIFICADO, "SIGEF-GEO (INCRA)", NA, NA, NA,
             "Motivo: SIGEF exige login gov.br e o acervo do INCRA está fora do ar; sem acesso aberto"),
    Criterio(3, _nome(3), PARCIAL, "SICAR (SFB)", f"WFS {config.CAMADA_SICAR} (ADR 0007)",
             "consulta sob demanda; data da consulta na ficha", "polígono do CAR consultado por UF",
             f"Status CA/SU: pendência; PE/notifica: indício; {_fracoes()}. Vínculo CAR-SNCR não verificado",
             None),
    Criterio(4, _nome(4), VERIFICADO, "MTE (Lista Suja)", "PDF oficial do MTE", "data \"Cadastro atualizado em\" do PDF",
             "nenhuma (só documento, por HMAC)", "Documento pseudonimizado consta na lista: pendência", "mte_lista_suja"),
    Criterio(5, _nome(5), VERIFICADO, "FUNAI", f"WFS {config.CAMADA_FUNAI_TIS}", "data da carga no lago (meta.carga)",
             "polígonos das terras indígenas", "Sobreposição com o CAR: pendência (fração do CAR; ADR 0014)",
             "funai_terras_indigenas"),
    Criterio(6, _nome(6), VERIFICADO, "INCRA (via CMR/FUNAI) e IBGE 2022",
             f"WFS {config.CAMADA_INCRA_QUILOMBOLAS}; IBGE Censo {config.QUILOMBOLAS_DATA_REFERENCIA[:4]}",
             f"carga no lago; IBGE em {config.QUILOMBOLAS_DATA_REFERENCIA}", "polígonos de territórios quilombolas",
             "Sobreposição com o CAR: pendência; em estudo, título anulado ou fase em branco: indício (ADR 0016)",
             "incra_quilombolas"),
    Criterio(7, _nome(7), VERIFICADO, "IBAMA", "termo de embargo (Portal de Dados Abertos)",
             "data da carga no lago (meta.carga)", "polígono, coordenada ou documento do embargo",
             f"Embargo por documento ou sobreposição: pendência; {_fracoes()}", "ibama_embargos"),
    Criterio(8, _nome(8), NAO_VERIFICADO, "CAR e SIGEF-GEO", NA, NA, NA,
             "Motivo: depende do critério 2, que não é verificável"),
    Criterio(9, _nome(9), VERIFICADO, "MMA (CNUC)", f"CKAN {config.CNUC_CONJUNTO} (dados.mma.gov.br)",
             "recurso do CKAN e data da carga no lago", "polígonos das UCs (ponto onde esquemático)",
             "Proteção integral: pendência; " + "APA, ARIE e RPPN (uso sustentável) e ponto: indício",
             "mma_unidades_conservacao"),
    Criterio(None, "Desmatamento após o corte (EUDR)", VERIFICADO, "INPE (DETER e PRODES)",
             f"WFS/arquivo TerraBrasilis ({config.URL_TERRABRASILIS})", "data da carga no lago; ano do PRODES",
             "polígonos de alerta DETER e incrementos PRODES",
             f"Alerta após {config.DATA_CORTE_EUDR[8:]}/{config.DATA_CORTE_EUDR[5:7]}/{config.DATA_CORTE_EUDR[:4]}; "
             f"PRODES confirma se cobertura ≥ {config.PRODES_LIMIAR_CONFIRMACAO:.0%}", "inpe_deter"),
)

TITULOS = ("AB+S", "Critério", "Situação", "Fonte", "Camada ou URL", "Versão e data", "Geometria", "Condição ou motivo",
           "Data da carga")


def linhas(datas: dict[str, str] | None = None) -> list[tuple[str, ...]]:
    """Uma tupla de texto por critério; `datas` mapeia fonte_lago -> data da carga."""
    datas = datas or {}
    saida = []
    for c in MATRIZ:
        if c.situacao == NAO_VERIFICADO:
            carga = NA
        else:
            carga = datas.get(c.fonte_lago or "") or "não disponível localmente"
        saida.append((str(c.n) if c.n else "EUDR", c.nome, c.situacao, c.fonte, c.camada, c.versao, c.geometria,
                      c.condicao, carga))
    return saida
