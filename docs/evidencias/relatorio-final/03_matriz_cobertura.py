"""Gera a matriz de cobertura dos critérios do AB+S (saida/matriz_cobertura.md e .tex) a partir de pipeline/cobertura.py.

Roda da raiz: .venv/bin/python docs/evidencias/relatorio-final/03_matriz_cobertura.py
A data da carga vem de meta.carga no lago; sem ela, "não disponível localmente".
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

from pipeline import cobertura  # noqa: E402
from pipeline.armazenamento import lago  # noqa: E402

SAIDA = Path(__file__).resolve().parent / "saida"


def datas_das_cargas() -> dict[str, str]:
    """Data da última carga bem-sucedida (status "ok") por fonte; se a última falhou, avisa."""
    try:
        d = lago.ler_ou_none("meta.carga", colunas=["fonte", "iniciada_em", "status"])
    except FileNotFoundError:
        return {}
    if d is None or d.empty:
        return {}
    saida = {}
    for fonte, g in d.sort_values("iniciada_em").groupby("fonte"):
        ultima = g.iloc[-1]
        if ultima["status"] == "ok":
            saida[fonte] = ultima["iniciada_em"].strftime("%d/%m/%Y")
        else:
            saida[fonte] = f"última carga falhou em {ultima['iniciada_em'].strftime('%d/%m/%Y')}"
    return saida


LATEX = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$", "&": r"\&", "%": r"\%", "#": r"\#",
         "_": r"\_\allowbreak{}", "/": r"/\allowbreak{}", ":": r":\allowbreak{}", "-": r"-\allowbreak{}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}", "≥": r"$\geq$", "<": r"$<$"}


def latex(texto: str) -> str:
    """Escapa em uma passada só (trocas em sequência reescapariam as barras já inseridas)."""
    return "".join(LATEX.get(c, c) for c in texto)


def markdown(linhas) -> str:
    out = ["# Matriz de cobertura dos critérios do AB+S", "",
           "Gerada de `pipeline/cobertura.py`; não editar à mão.", "",
           "| " + " | ".join(cobertura.TITULOS) + " |", "|" + "---|" * len(cobertura.TITULOS)]
    out += ["| " + " | ".join(c.replace("|", "/") for c in l) + " |" for l in linhas]
    return "\n".join(out) + "\n"


def tex(linhas) -> str:
    # Colunas curtas: n, critério, situação, fonte e camada, geometria, condição, carga.
    cab = ["AB+S", "Critério", "Situação", "Fonte e camada", "Geometria", "Condição ou motivo", "Carga"]
    corpo = []
    for n, crit, sit, fonte, camada, _versao, geo, cond, carga in linhas:
        corpo.append(" & ".join(latex(x) for x in (n, crit, sit, f"{fonte}; {camada}", geo, cond, carga)) + r" \\")
    return "\n".join([
        r"% Gerado por docs/evidencias/relatorio-final/03_matriz_cobertura.py; não editar à mão.",
        r"\begin{table}[htbp]", r"\centering", r"\scriptsize", r"\setlength{\tabcolsep}{3pt}",
        r"\caption{Cobertura dos critérios do AgroBrasil+Sustentável pelo AgroValid}",
        r"\begin{tabularx}{\textwidth}{@{}p{0.9cm}>{\raggedright\arraybackslash}p{1.9cm}>{\raggedright\arraybackslash}p{1.4cm}"
        r">{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{1.6cm}"
        r">{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{1.9cm}@{}}",
        r"\toprule", " & ".join(r"\textbf{%s}" % latex(c) for c in cab) + r" \\", r"\midrule",
        *corpo, r"\bottomrule", r"\end{tabularx}", r"\end{table}", ""])


def main(saida: Path = SAIDA):
    linhas = cobertura.linhas(datas_das_cargas())
    saida.mkdir(exist_ok=True)
    (saida / "matriz_cobertura.md").write_text(markdown(linhas), encoding="utf-8")
    (saida / "matriz_cobertura.tex").write_text(tex(linhas), encoding="utf-8")
    print(f"{len(linhas)} linhas gravadas em {saida}")


if __name__ == "__main__":
    main()
