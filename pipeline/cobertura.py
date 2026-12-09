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


def _lista(itens) -> str:
    """"a, b e c" a partir de uma tupla de config (nomes em minúsculas, exceto siglas e nomes próprios)."""
    itens = [str(i) for i in itens]
    return ", ".join(itens[:-1]) + " e " + itens[-1] if len(itens) > 1 else itens[0]


def _quilombola_indicio() -> str:
    return _lista(i.lower() for i in config.QUILOMBOLAS_INDICIO)


def _uc_indicio() -> str:
    return _lista(config.UC_CATEGORIAS_INDICIO)


def _prodes_certo() -> int:
    """Primeiro ano PRODES tratado como pendência: o PRODES do ano da data de corte começa antes dela (indício)."""
    return int(config.DATA_CORTE_EUDR[:4]) + 2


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
    fonte_lago: str | tuple[tuple[str, str], ...] | None = None  # SOB_DEMANDA, fonte ou ((rótulo, fonte), ...)   # nome da fonte em meta.carga, para a data da carga


def _nome(n: int) -> str:
    return str(ab_s.CRITERIOS.loc[ab_s.CRITERIOS["n"] == n, "criterio_ab_s"].iloc[0])


def _motivo(n: int) -> str:
    return "Motivo: " + str(ab_s.CRITERIOS.loc[ab_s.CRITERIOS["n"] == n, "observacao"].iloc[0])


_SITUACAO = {"verifica": VERIFICADO, "parcial": PARCIAL, "não verifica": NAO_VERIFICADO}


def _situacao(n: int) -> str:
    return _SITUACAO[str(ab_s.CRITERIOS.loc[ab_s.CRITERIOS["n"] == n, "cobertura_projeto"].iloc[0])]


NA = "não se aplica"
SOB_DEMANDA = "consulta sob demanda (SICAR)"

MATRIZ: tuple[Criterio, ...] = (
    Criterio(1, _nome(1), _situacao(1), "INCRA (SNCR)", NA, NA, NA,
             _motivo(1)),
    Criterio(2, _nome(2), _situacao(2), "SIGEF-GEO (INCRA)", NA, NA, NA,
             _motivo(2)),
    Criterio(3, _nome(3), _situacao(3), "SICAR (SFB)", f"WFS {config.CAMADA_SICAR} (ADR 0007)",
             "consulta sob demanda; data da consulta na ficha", "polígono do CAR consultado por UF",
             f"Status CA/SU: pendência; PE/notifica: indício; {_fracoes()}. Vínculo CAR-SNCR não verificado",
             SOB_DEMANDA),
    Criterio(4, _nome(4), _situacao(4), "MTE (Lista Suja)", "PDF oficial do MTE", "data \"Cadastro atualizado em\" do PDF",
             "nenhuma (só documento, por HMAC)", "Documento pseudonimizado consta na lista: pendência; documento não informado: não verificado (inconclusivo)",
             "mte_lista_suja"),
    Criterio(5, _nome(5), _situacao(5), "FUNAI", f"WFS {config.CAMADA_FUNAI_TIS}", "data da carga no lago (meta.carga)",
             "polígonos das terras indígenas", "Sobreposição com o CAR: pendência (fração do CAR; ADR 0014); fase \"Em Estudo\": indício",
             "funai_terras_indigenas"),
    Criterio(6, _nome(6), _situacao(6), "INCRA (via CMR/FUNAI) e IBGE 2022",
             f"WFS {config.CAMADA_INCRA_QUILOMBOLAS}; IBGE Censo {config.QUILOMBOLAS_DATA_REFERENCIA[:4]}",
             f"carga no lago; IBGE em {config.QUILOMBOLAS_DATA_REFERENCIA}", "polígonos de territórios quilombolas",
             "Sobreposição com o CAR: pendência; situação " + _quilombola_indicio() + ": indício (ADR 0016)",
             "incra_quilombolas"),
    Criterio(7, _nome(7), _situacao(7), "IBAMA", "termo de embargo (Portal de Dados Abertos)",
             "data da carga no lago (meta.carga)", "cruzamento espacial: perímetro do CAR × polígono ou coordenada do embargo; pareamento cadastral: documento "
             "(HMAC), sem geometria",
             f"Embargo ativo por documento ou sobreposição: pendência; embargo desembargado: só histórico, não conta; "
             f"{_fracoes()}", "ibama_embargos"),
    Criterio(8, _nome(8), _situacao(8), "CAR e SIGEF-GEO", NA, NA, NA,
             _motivo(8)),
    Criterio(9, _nome(9), _situacao(9), "MMA (CNUC)", f"CKAN {config.CNUC_CONJUNTO} (dados.mma.gov.br)",
             "recurso do CKAN e data da carga no lago", "polígonos das UCs (ponto onde esquemático)",
             "Pendência: proteção integral e as demais de uso sustentável (Floresta, RESEX, RDS, Reserva de Fauna); indício: "
             + _uc_indicio() + ", UC só com ponto e polígono \"" + config.UC_POLIGONO_ESQUEMATICO.lower() + "\"",
             "mma_unidades_conservacao"),
    Criterio(None, "Desmatamento após o corte (EUDR)", VERIFICADO, "INPE (DETER e PRODES)",
             f"WFS/arquivo TerraBrasilis ({config.URL_TERRABRASILIS})", "data da carga no lago; ano do PRODES",
             "polígonos de alerta DETER e incrementos PRODES",
             f"Alerta após {config.DATA_CORTE_EUDR[8:]}/{config.DATA_CORTE_EUDR[5:7]}/{config.DATA_CORTE_EUDR[:4]}. "
             f"Ordem para cada alerta DETER (cobertura sobre o alerta inteiro, limiar {config.PRODES_LIMIAR_CONFIRMACAO:.0%}): "
             f"1) PRODES posterior ≥ limiar: confirmado; 2) senão, PRODES anterior ≥ limiar: já suprimido antes; "
             f"3) senão, alerta após 31/07 do último ano publicado: aguardando consolidação; 4) senão: não confirmado. "
             f"Pendência: alerta confirmado ou PRODES ≥ {_prodes_certo()}; indício: PRODES {_prodes_certo() - 1} ou "
             f"alerta dentro do imóvel em qualquer outra situação (já suprimido, aguardando, não confirmado); "
             f"no resto do imóvel fora da área de produção, todo achado é indício",
             (("DETER", "inpe_deter"), ("PRODES", "inpe_prodes"))),
)

TITULOS = ("AB+S", "Critério", "Situação", "Fonte", "Camada ou URL", "Versão e data", "Geometria", "Condição ou motivo",
           "Data da carga")


def _carga(fonte_lago, datas: dict[str, str]) -> str:
    if fonte_lago == SOB_DEMANDA:
        return SOB_DEMANDA
    pares = fonte_lago if isinstance(fonte_lago, tuple) else (("", fonte_lago or ""),)
    partes = [(f"{r} " if r else "") + (datas.get(f) or "não disponível localmente") for r, f in pares]
    return "; ".join(partes)


def linhas(datas: dict[str, str] | None = None) -> list[tuple[str, ...]]:
    """Uma tupla de texto por critério; `datas` mapeia fonte do lago -> texto da data (ou "última carga falhou em …")."""
    datas = datas or {}
    saida = []
    for c in MATRIZ:
        if c.situacao == NAO_VERIFICADO:
            carga = NA
        else:
            carga = _carga(c.fonte_lago, datas)
        saida.append((str(c.n) if c.n else "EUDR", c.nome, c.situacao, c.fonte, c.camada, c.versao, c.geometria,
                      c.condicao, carga))
    return saida
