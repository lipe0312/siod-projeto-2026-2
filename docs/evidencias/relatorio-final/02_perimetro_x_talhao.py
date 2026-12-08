"""Perímetro do CAR × talhão (área de produção declarada), pelo mesmo caminho do pré-diagnóstico (ADR 0018: o
desmatamento cruza com a área declarada; o resto do imóvel vira risco de legalidade e de mistura).

O mesmo CAR sintético de tests/ (caixa de 0,01°) e o talhão de tests/dados/area_producao/talhao.kml, com dois alertas
DETER: A1 dentro do imóvel e fora do talhão; A2 dentro do talhão. Três cenários: sem área declarada (cruza o imóvel
inteiro), com o talhão, e com uma área declarada metade fora do CAR (aviso).

Roda da raiz, offline:

    .venv/bin/python docs/evidencias/relatorio-final/02_perimetro_x_talhao.py

Grava saida/perimetro_x_talhao.png (matplotlib), .tex (booktabs) e .md. Sai com código 1 se algum cenário não der o
esperado. Compara estados, não frases.
"""

import math
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(RAIZ), str(RAIZ / "tests")]

import shapely  # noqa: E402

from pipeline import prediagnostico, vetor  # noqa: E402
from test_prediagnostico import CAR, X0, Y0, alertas, car, embargos, lista_suja, prodes  # noqa: E402

SAIDA = Path(__file__).parent / "saida"
KML = RAIZ / "tests" / "dados" / "area_producao" / "talhao.kml"
A1_SO_NO_CAR = shapely.box(X0 + 0.007, Y0 + 0.007, X0 + 0.009, Y0 + 0.009)  # no imóvel, fora do talhão
A2_NO_TALHAO = shapely.box(X0 + 0.0025, Y0 + 0.0025, X0 + 0.0035, Y0 + 0.0035)  # no talhão, fora do furo
METADE_FORA = shapely.MultiPolygon([shapely.box(X0 + 0.008, Y0 + 0.002, X0 + 0.012, Y0 + 0.004)])


def _ha(geom) -> float:
    return float(shapely.area(prediagnostico.sicar.projetar(geom)) / 1e4)


def _area(geom, arquivo):
    return {"geometria": geom, "arquivo": arquivo, "crs": "WGS 84", "motivo": None}


def _situacao(ficha, chave):
    return next((c["situacao"] for c in ficha["criterios"] if c["chave"] == chave), "não se aplica")


def _ids(df):
    """Alertas que contam no cruzamento (os que só encostam na borda, classe tangente, não contam)."""
    if df is None or df.empty:
        return "nenhum"
    contam = df[df["classe"].isin(prediagnostico.CLASSES_DENTRO)]
    return ", ".join(sorted(str(i).upper() for i in contam["id_alerta"])) or "nenhum"


def rodar() -> tuple[list[dict], dict]:
    talhao, _ = vetor.ler_area_producao(KML)
    alt = alertas(("a1", A1_SO_NO_CAR, "2024-06-01"), ("a2", A2_NO_TALHAO, "2024-06-01"))
    car_ha = _ha(CAR)
    cenarios = [  # (cenário, área declarada, esperado: desmatamento, resto, aviso, alertas cruzados, alertas no resto)
        ("Sem área declarada (imóvel inteiro)", None, ("indício", "não se aplica", False, "A1, A2", "nenhum")),
        ("Com o talhão (talhao.kml)", _area(talhao, "talhao.kml"), ("indício", "indício", False, "A2", "A1")),
        ("Área declarada metade fora do CAR", _area(METADE_FORA, "metade_fora.geojson"),
         ("sem ocorrência", "indício", True, "nenhum", "A1, A2")),
    ]
    linhas = []
    for nome, area, esperado in cenarios:
        ficha = prediagnostico.diagnosticar(car(), embargos(), alt, lista_suja(), prodes(), ultimo_ano_prodes=2025,
                                            area_producao=area)
        resumo = ficha.get("area_producao") or {}
        ev = ficha["evidencias"]
        desm, resto = _situacao(ficha, "desmatamento"), _situacao(ficha, "desmatamento_resto")
        aviso = next(c["aviso"] for c in ficha["criterios"] if c["chave"] == "desmatamento")
        area_ha = resumo.get("area_ha")
        linhas.append({
            "cenario": nome, "area_ha": area_ha, "fracao_do_car": (area_ha - _ha(shapely.difference(
                area["geometria"], CAR))) / car_ha if area_ha else None,
            "fracao_fora_do_car": resumo.get("fracao_fora_do_car"), "resto_ha": resumo.get("resto_ha"),
            "alertas_cruzados": _ids(ev["alertas"]), "alertas_resto": _ids(ev.get("alertas_resto")),
            "desmatamento": desm, "resto": resto, "resultado": ficha["resultado"]["situacao"], "aviso": aviso,
            "confere": (desm, resto, bool(aviso), _ids(ev["alertas"]), _ids(ev.get("alertas_resto"))) == esperado})
    geometrias = {"car": CAR, "talhao": talhao, "metade_fora": METADE_FORA, "A1": A1_SO_NO_CAR, "A2": A2_NO_TALHAO}
    return linhas, {"car_ha": car_ha, "geometrias": geometrias}


def resumo(linhas):
    return f"{sum(l['confere'] for l in linhas)} de {len(linhas)} conferem"


def _num(v, fmt):
    return "—" if v is None else format(v, fmt).replace(".", ",")  # decimal com vírgula (pt-BR)


def para_markdown(linhas, extra) -> str:
    texto = ["# Perímetro do CAR × talhão (ADR 0018)", "",
             f"CAR sintético de {_num(extra['car_ha'], '.1f')} ha. A1: alerta dentro do imóvel e fora do talhão; A2: alerta "
             "dentro do talhão. Frações sobre a área do CAR e sobre a área declarada.", "",
             "| Cenário | Área declarada (ha) | % do CAR coberta | % da área fora do CAR | Resto do imóvel (ha) | "
             "Alertas no cruzamento | Alertas no resto | Desmatamento | Resto do imóvel | Resultado | Aviso | Confere |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    texto += [f"| {l['cenario']} | {_num(l['area_ha'], '.1f')} | {_num(l['fracao_do_car'], '.1%')} | "
              f"{_num(l['fracao_fora_do_car'], '.1%')} | {_num(l['resto_ha'], '.1f')} | {l['alertas_cruzados']} | "
              f"{l['alertas_resto']} | {l['desmatamento']} | {l['resto']} | {l['resultado']} | {l['aviso'] or '—'} | "
              f"{'sim' if l['confere'] else 'NÃO'} |" for l in linhas]
    return "\n".join(texto + ["", f"**{resumo(linhas)}**", "", "![Perímetro × talhão](perimetro_x_talhao.png)", ""])


def _tex(s: str) -> str:
    return s.replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")


def para_tex(linhas, extra) -> str:
    texto = [r"% Gerado por docs/evidencias/relatorio-final/02_perimetro_x_talhao.py (requer \usepackage{booktabs})",
             r"\begin{table}[htbp]", r"\centering\scriptsize",
             f"\\caption{{Perímetro do CAR ({_num(extra['car_ha'], '.1f')} ha) $\\times$ área de produção declarada: A1 no "
             r"imóvel e fora do talhão, A2 no talhão (ADR 0018)}", r"\label{tab:perimetro-talhao}",
             r"\begin{tabular}{p{3.2cm}rrrrllllc}", r"\toprule",
             r"Cenário & Área (ha) & \% do CAR & \% fora do CAR & Resto (ha) & Cruzados & No resto & Desmatamento & "
             r"Resto do imóvel & Confere \\", r"\midrule"]
    texto += [f"{_tex(l['cenario'])} & {_num(l['area_ha'], '.1f')} & {_tex(_num(l['fracao_do_car'], '.1%'))} & "
              f"{_tex(_num(l['fracao_fora_do_car'], '.1%'))} & {_num(l['resto_ha'], '.1f')} & {l['alertas_cruzados']} "
              f"& {l['alertas_resto']} & {l['desmatamento']} & {l['resto']} & {'sim' if l['confere'] else 'NÃO'} \\\\"
              for l in linhas]
    avisos = "; ".join(f"{_tex(l['cenario'])}: {_tex(l['aviso'])}" for l in linhas if l["aviso"])
    texto += [r"\bottomrule", r"\end{tabular}", f"\\par\\smallskip Aviso --- {avisos or 'nenhum'}. {resumo(linhas)}.",
              r"\end{table}", ""]
    return "\n".join(texto)


def figura(extra, caminho: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path as MPath

    def desenhar(ax, geom, **estilo):
        for p in getattr(geom, "geoms", [geom]):
            aneis = [p.exterior, *p.interiors]
            vert = [c for a in aneis for c in a.coords]
            cod = [c for a in aneis for c in [MPath.MOVETO] + [MPath.LINETO] * (len(a.coords) - 2) + [MPath.CLOSEPOLY]]
            ax.add_patch(PathPatch(MPath(vert, cod), **estilo))

    g = extra["geometrias"]
    fig, ax = plt.subplots(figsize=(6.0, 6.4), dpi=150)
    desenhar(ax, g["car"], facecolor="#f2efe6", edgecolor="#5b5b5b", lw=1.6, label="Perímetro do CAR")
    desenhar(ax, g["talhao"], facecolor="#cfe3c4", edgecolor="#3d7a33", lw=1.2, label="Talhão declarado (com furo)")
    desenhar(ax, g["metade_fora"], facecolor="none", edgecolor="#8a6d1f", lw=1.2, ls="--",
             label="Área declarada metade fora (aviso)")
    desenhar(ax, g["A1"], facecolor="#e8a39a", edgecolor="#a3352a", lw=1.2, label="A1: no imóvel, fora do talhão")
    desenhar(ax, g["A2"], facecolor="#a3352a", edgecolor="#5e1d16", lw=1.2, label="A2: dentro do talhão")
    for nome in ("A1", "A2"):
        c = g[nome].centroid
        ax.annotate(nome, (c.x, c.y), ha="center", va="center", fontsize=8, color="white" if nome == "A2" else "black")
    x0, y0, x1, y1 = shapely.union_all(list(g.values())).bounds
    ax.set_xlim(x0 - 0.001, x1 + 0.001)
    ax.set_ylim(y0 - 0.001, y1 + 0.001)
    ax.set_aspect(1 / math.cos(math.radians(abs(Y0))))  # metro ≈ metro nos dois eixos
    ax.set_xlabel("longitude (graus, SIRGAS 2000)")
    ax.set_ylabel("latitude")
    ax.ticklabel_format(useOffset=False)
    ax.tick_params(labelsize=7)
    ax.set_title("Perímetro do CAR × talhão: o desmatamento cruza com a área declarada", fontsize=9)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=7, frameon=False)
    fig.tight_layout()
    fig.savefig(caminho, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


def gravar(linhas, extra, pasta: Path = SAIDA) -> dict[str, Path]:
    pasta.mkdir(parents=True, exist_ok=True)
    caminhos = {"md": pasta / "perimetro_x_talhao.md", "tex": pasta / "perimetro_x_talhao.tex",
                "png": pasta / "perimetro_x_talhao.png"}
    caminhos["md"].write_text(para_markdown(linhas, extra), encoding="utf-8")
    caminhos["tex"].write_text(para_tex(linhas, extra), encoding="utf-8")
    figura(extra, caminhos["png"])
    return caminhos


def main() -> int:
    linhas, extra = rodar()
    print(f"CAR: {_num(extra['car_ha'], '.1f')} ha")
    for l in linhas:
        print(f"[{'ok' if l['confere'] else 'ERRO'}] {l['cenario']}: área {_num(l['area_ha'], '.1f')} ha, "
              f"{_num(l['fracao_do_car'], '.1%')} do CAR, {_num(l['fracao_fora_do_car'], '.1%')} fora do CAR, resto "
              f"{_num(l['resto_ha'], '.1f')} ha; cruzados {l['alertas_cruzados']}, no resto {l['alertas_resto']}; "
              f"desmatamento {l['desmatamento']}, resto {l['resto']}, resultado {l['resultado']}; "
              f"aviso: {l['aviso'] or '—'}")
    for caminho in gravar(linhas, extra).values():
        print(f"gravado {caminho.relative_to(RAIZ)}")
    print(resumo(linhas))
    return 0 if all(l["confere"] for l in linhas) else 1


if __name__ == "__main__":
    sys.exit(main())
