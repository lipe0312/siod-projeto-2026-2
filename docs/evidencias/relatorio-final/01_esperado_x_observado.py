"""Esperado × observado: casos de triagem com indício ou pendência, sem indício nas fontes consultadas e com
verificação incompleta (inconclusivo), rodados pelo mesmo caminho do pré-diagnóstico (prediagnostico.diagnosticar
e, no ponto em dois CARs, prediagnostico.executar).

Roda da raiz, offline (só geometria sintética e as fábricas de tests/):

    .venv/bin/python docs/evidencias/relatorio-final/01_esperado_x_observado.py

Compara estados (pendência, indício, sem ocorrência, inconclusivo), não frases: o texto da ficha pode mudar sem mudar
a regra. Grava saida/esperado_x_observado.md e .tex (booktabs). Sai com código 1 se algum caso não conferir.
O documento de teste entra só como hash (HMAC com a chave de teste); nenhum CPF/CNPJ vai para a saída.
"""

import sys
from pathlib import Path
from unittest import mock

RAIZ = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(RAIZ), str(RAIZ / "tests")]

import pandas as pd  # noqa: E402
import shapely  # noqa: E402

from conftest import CPF_VALIDO  # noqa: E402
from pipeline import prediagnostico  # noqa: E402
from test_fontes_sobreposicao import COBRE, com_protegidas, ti, uc  # noqa: E402
from test_prediagnostico import (DENTRO, FORA, NA_DIVISA, X0, Y0, alertas, car, diagnosticar,  # noqa: E402
                                 embargos, lista_suja, prodes)

SAIDA = Path(__file__).parent / "saida"
COM_INDICIO = "com indício ou pendência"
SEM_INDICIO = "sem indício nas fontes consultadas"
INCONCLUSIVO = "verificação incompleta"


def _ponto_em_dois_cars():
    """O ponto cai em dois CARs ativos: o SICAR e o contorno das UFs entram como funções injetadas (sem rede)."""
    dois = pd.concat([car(), car().assign(cod_imovel="MG-3148103-" + "B" * 32)], ignore_index=True)

    class Resposta:
        entrada = {"servico": "sicar", "requisicoes": []}

    with mock.patch.object(prediagnostico.territorio, "uf_do_ponto", lambda lat, lon: "MG"), \
            mock.patch.object(prediagnostico.sicar, "consultar_ponto", lambda lat, lon, uf, atualizar: (dois, Resposta())):
        return prediagnostico.executar(lat=Y0 + 0.005, lon=X0 + 0.005)


# (caso, categoria, critério, situação esperada do critério, resultado esperado, como roda)
CASOS = [
    ("Embargo por polígono dentro do imóvel", COM_INDICIO, "embargo", "pendência", "com pendência",
     lambda: diagnosticar(emb=embargos(("e1", DENTRO, None, None)))),
    ("Embargo só por coordenada dentro do imóvel", COM_INDICIO, "embargo", "pendência", "com pendência",
     lambda: diagnosticar(emb=embargos(("e1", None, (Y0 + 0.005, X0 + 0.005), None)))),
    ("Embargo longe do imóvel, achado pelo documento (hash)", COM_INDICIO, "embargo", "pendência", "com pendência",
     lambda: diagnosticar(emb=embargos(("e1", FORA, None, CPF_VALIDO)), documento=CPF_VALIDO)),
    ("Alerta DETER confirmado pelo PRODES", COM_INDICIO, "desmatamento", "pendência", "com pendência",
     lambda: diagnosticar(alt=alertas(("a1", DENTRO, "2022-09-10")), prd=prodes(("p1", DENTRO, 2023, "2023-07-15")))),
    ("Alerta DETER aguardando consolidação do PRODES", COM_INDICIO, "desmatamento", "indício", "com indício",
     lambda: diagnosticar(alt=alertas(("a1", DENTRO, "2025-08-28")))),
    ("Polígono PRODES 2021 (começa antes do corte)", COM_INDICIO, "desmatamento", "indício", "com indício",
     lambda: diagnosticar(prd=prodes(("p1", DENTRO, 2021, "2021-07-15")))),
    ("Terra indígena regularizada sobre o imóvel", COM_INDICIO, "terra_indigena", "pendência", "com pendência",
     lambda: com_protegidas(terra_indigena=ti(("1", "Regularizada", COBRE)))),
    ("Unidade de conservação só com ponto dentro", COM_INDICIO, "unidade_conservacao", "indício", "com indício",
     lambda: com_protegidas(unidade_conservacao=uc(("1", "Parque", "Proteção Integral",
                                                    shapely.Point(X0 + 0.003, Y0 + 0.003))))),
    ("Alerta DETER só na divisa (tangente, 10 m)", SEM_INDICIO, "desmatamento", "sem ocorrência",
     "sem pendência nas fontes verificadas", lambda: diagnosticar(alt=alertas(("a1", NA_DIVISA, "2022-09-10")))),
    ("Imóvel sem nada nas fontes", SEM_INDICIO, "embargo", "sem ocorrência", "sem pendência nas fontes verificadas",
     lambda: diagnosticar(documento=CPF_VALIDO)),
    ("Fonte de terra indígena não carregada", INCONCLUSIVO, "terra_indigena", "inconclusivo", "inconclusivo",
     lambda: com_protegidas(terra_indigena=None)),
    ("Ponto dentro de dois CARs", INCONCLUSIVO, "car", "inconclusivo", "inconclusivo", _ponto_em_dois_cars),
    ("PRODES indisponível com alerta dentro", INCONCLUSIVO, "desmatamento", "inconclusivo", "inconclusivo",
     lambda: prediagnostico.diagnosticar(car(), embargos(), alertas(("a1", DENTRO, "2023-09-10")),
                                         lista_suja(), prodes(),
                                         falha_prodes="PRODES indisponível em 2026-10-30 (HTTPError)")),
]


def rodar() -> list[dict]:
    """Roda cada caso e devolve uma linha por caso com o esperado, o observado e se confere."""
    linhas = []
    for caso, categoria, chave, crit_esperado, res_esperado, executar in CASOS:
        ficha = executar()
        crit = next(c["situacao"] for c in ficha["criterios"] if c["chave"] == chave)
        resultado = ficha["resultado"]["situacao"]
        # O sistema nunca diz "conforme" (ADR 0013): se aparecer, o caso não confere.
        sem_conforme = all(c["situacao"] != "conforme" for c in ficha["criterios"])
        linhas.append({"caso": caso, "categoria": categoria, "criterio": chave,
                       "esperado": f"{crit_esperado} / {res_esperado}", "observado": f"{crit} / {resultado}",
                       "confere": crit == crit_esperado and resultado == res_esperado and sem_conforme})
    return linhas


def resumo(linhas: list[dict]) -> str:
    return f"{sum(l['confere'] for l in linhas)} de {len(linhas)} conferem"


def para_markdown(linhas: list[dict]) -> str:
    texto = ["# Esperado × observado dos casos de triagem", "",
             "Gerado por `01_esperado_x_observado.py` (offline, geometria sintética). Esperado e observado: situação "
             "do critério / resultado geral da ficha.", "",
             "| # | Caso | Categoria | Critério | Esperado | Observado | Confere |", "|---|---|---|---|---|---|---|"]
    texto += [f"| {i} | {l['caso']} | {l['categoria']} | `{l['criterio']}` | {l['esperado']} | {l['observado']} | "
              f"{'sim' if l['confere'] else 'NÃO'} |" for i, l in enumerate(linhas, 1)]
    return "\n".join(texto + ["", f"**{resumo(linhas)}**", ""])


def _tex(s: str) -> str:
    return s.replace("\\", r"\textbackslash{}").replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")


def para_tex(linhas: list[dict]) -> str:
    texto = [r"% Gerado por docs/evidencias/relatorio-final/01_esperado_x_observado.py (requer \usepackage{booktabs})",
             r"\begin{table}[htbp]", r"\centering\scriptsize",
             r"\caption{Esperado $\times$ observado dos casos de triagem (situação do critério / resultado geral)}",
             r"\label{tab:esperado-observado}", r"\begin{tabular}{rp{4.2cm}p{2.4cm}lp{2.6cm}p{2.6cm}c}", r"\toprule",
             r"\# & Caso & Categoria & Critério & Esperado & Observado & Confere \\", r"\midrule"]
    texto += [f"{i} & {_tex(l['caso'])} & {_tex(l['categoria'])} & \\texttt{{{_tex(l['criterio'])}}} & "
              f"{_tex(l['esperado'])} & {_tex(l['observado'])} & {'sim' if l['confere'] else 'NÃO'} \\\\"
              for i, l in enumerate(linhas, 1)]
    texto += [r"\bottomrule", r"\end{tabular}", f"\\par\\smallskip {resumo(linhas)}", r"\end{table}", ""]
    return "\n".join(texto)


def gravar(linhas: list[dict], pasta: Path = SAIDA) -> dict[str, Path]:
    pasta.mkdir(parents=True, exist_ok=True)
    caminhos = {"md": pasta / "esperado_x_observado.md", "tex": pasta / "esperado_x_observado.tex"}
    caminhos["md"].write_text(para_markdown(linhas), encoding="utf-8")
    caminhos["tex"].write_text(para_tex(linhas), encoding="utf-8")
    return caminhos


def main() -> int:
    linhas = rodar()
    for i, l in enumerate(linhas, 1):
        print(f"{i:2d}. [{'ok' if l['confere'] else 'ERRO'}] {l['caso']}: esperado {l['esperado']}; "
              f"observado {l['observado']}")
    for caminho in gravar(linhas).values():
        print(f"gravado {caminho.relative_to(RAIZ)}")
    print(resumo(linhas))
    return 0 if all(l["confere"] for l in linhas) else 1


if __name__ == "__main__":
    sys.exit(main())
