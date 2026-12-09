"""Cadeia de rastreabilidade de uma sinalização da ficha até a origem (issue #56), na última execução de demonstração
gravada no lago: rótulo na ficha → diag.criterio → diag.evidencia → registro em ref.* → carga em meta.carga →
diag.execucao.versao_codigo. Um embargo e um alerta DETER confirmado pelo PRODES. Grava saida/rastreabilidade.md.
Confere também (issue #60) que o registro de origem ainda está na carga usada pela evidência, a carga do incremento
PRODES e o resultado_id/execucao_id que a ficha gravada mostra, para fechar o elo ficha → lago.

Roda da raiz: .venv/bin/python docs/evidencias/relatorio-final/04_rastreabilidade.py
Só lê o lago (data/lago) e o JSON das fichas (data/saidas/prediagnostico), offline. Documento do proprietário não sai: colunas de documento e geometria ficam de fora.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

import pandas as pd  # noqa: E402

from pipeline import config  # noqa: E402
from pipeline.armazenamento import contratos, lago  # noqa: E402
from pipeline.ficha_html import SIMBOLO  # noqa: E402

SAIDA = Path(__file__).resolve().parent / "saida"
# Colunas de ref que não vão para a saída: documento (mesmo pseudonimizado) e geometria (pesada; está no lago).
FORA_DA_SAIDA = ("documento_hash", "tipo_documento", "geometria_wkt", "alertas")
CARGA = ("fonte", "tipo_dado", "iniciada_em", "status", "url", "sha256_entrada", "registros_produzidos")
CHAVE_REF = {"ref.embargo_ibama": "id_embargo", "ref.alerta_deter": "id_alerta", "ref.desmatamento_prodes": "uuid"}
NOVOS = ("fracao_prodes_posterior", "fracao_prodes_anterior", "uuids_prodes_posterior")
RECARREGADO = "registro recarregado: versão diferente da usada"
CPF_CNPJ = re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b|\b\d{11}\b|\b\d{14}\b")


def _valor(v) -> str:
    if v is None or (not isinstance(v, (list, dict)) and pd.isna(v)):
        return "—"
    if isinstance(v, float):
        return f"{v:.4f}"
    if isinstance(v, pd.Timestamp):
        return v.strftime("%d/%m/%Y %H:%M") if (v.hour or v.minute) else v.strftime("%d/%m/%Y")
    return str(v).replace("|", "/")


def _tabela(d: dict) -> list[str]:
    return ["| campo | valor |", "|---|---|", *[f"| `{k}` | {_valor(v)} |" for k, v in d.items()], ""]


def ultima_demonstracao() -> pd.Series | None:
    ex = lago.ler_ou_none("diag.execucao")
    if ex is None:
        return None
    ex = ex[ex["tipo"] == "demonstracao"].sort_values("iniciada_em")
    return None if ex.empty else ex.iloc[-1]


def registro_ref(tabela: str, registro_id: str, uf: str | None = None) -> dict | None:
    chave = CHAVE_REF[tabela]
    nomes = [c.nome for c in contratos.carregar(tabela).colunas if c.nome not in FORA_DA_SAIDA]
    particao = uf if tabela == "ref.desmatamento_prodes" else None
    df = lago.ler_ou_none(tabela, colunas=nomes, particao=particao)
    if df is None:
        return None
    achado = df[df[chave].astype(str) == str(registro_id)]
    return None if achado.empty else achado.iloc[0].to_dict()


def carga(carga_id) -> dict | None:
    m = lago.ler_ou_none("meta.carga")
    if m is None or not isinstance(carga_id, str):
        return None
    achado = m[m["carga_id"] == carga_id]
    return None if achado.empty else {"carga_id": carga_id, **achado.iloc[0][list(CARGA)].to_dict()}


def aviso_de_carga(ref: dict | None, carga_evidencia) -> str | None:
    """Aviso se o registro de origem no estado vigente veio de outra carga que não a da evidência."""
    if not ref or not isinstance(carga_evidencia, str) or not isinstance(ref.get("carga_id"), str):
        return None
    if ref["carga_id"] == carga_evidencia:
        return None
    return (f"> **Aviso: {RECARREGADO}.** A evidência usou a carga `{carga_evidencia}`; o registro vigente em "
            f"`ref.*` é da carga `{ref['carga_id']}`.")


def ids_da_ficha(arquivo, pasta: Path) -> dict | None:
    """execucao_id e resultado_id que a ficha gravada (o JSON ao lado do HTML) mostra; None se não há ficha."""
    if not isinstance(arquivo, str) or not arquivo:
        return None
    caminho = pasta / Path(arquivo).with_suffix(".json")
    if not caminho.exists():
        return None
    consulta = json.loads(caminho.read_text(encoding="utf-8")).get("consulta") or {}
    return {k: consulta.get(k) for k in ("execucao_id", "resultado_id")}


def _elo_da_ficha(res: pd.Series, pasta: Path) -> list[str]:
    ids = ids_da_ficha(res["ficha"], pasta)
    out = ["**0. Chaves que a ficha mostra** (seção Rastreabilidade)", ""]
    if ids is None:
        return out + [f"Ficha `{_valor(res['ficha'])}` não encontrada em `{pasta.name}/`; o elo ficha → lago não "
                      "pôde ser conferido.", ""]
    out += _tabela({"execucao_id na ficha": ids["execucao_id"], "resultado_id na ficha": ids["resultado_id"],
                    "execucao_id no lago": res["execucao_id"], "resultado_id no lago": res["resultado_id"]})
    if not ids["execucao_id"] or not ids["resultado_id"]:
        out += ["Ficha gravada antes da issue #60: não traz as chaves; o elo ficha → lago fica sem conferência.", ""]
    elif (ids["execucao_id"], ids["resultado_id"]) == (res["execucao_id"], res["resultado_id"]):
        out += ["As chaves da ficha são as mesmas de `diag.resultado_imovel`.", ""]
    else:
        out += ["> **Aviso:** a ficha em disco é de outra execução (foi regravada depois desta).", ""]
    return out


def cadeia(titulo: str, ev: pd.Series, res: pd.Series, crit: pd.Series, execucao: pd.Series,
           fichas: Path | None = None) -> list[str]:
    detalhes = json.loads(ev["detalhes_json"]) if isinstance(ev["detalhes_json"], str) else {}
    detalhes = {k: v for k, v in detalhes.items() if "documento" not in k}
    out = [f"## {titulo}", "",
           f"**1. Rótulo na ficha** (`{res['ficha'] or 'ficha não gravada'}`, CAR `{res['cod_imovel']}`): "
           f"{crit['criterio']} · {SIMBOLO.get(crit['situacao'], '')} {crit['situacao']}", "",
           *_elo_da_ficha(res, fichas or config.PREDIAGNOSTICO),
           "**2. `diag.criterio`**", "",
           *_tabela({k: crit[k] for k in ("resultado_id", "chave", "criterio_ab_s", "situacao", "evidencia",
                                          "fonte", "aviso")}),
           "**3. `diag.evidencia`**", "",
           *_tabela({k: ev[k] for k in ("evidencia_id", "chave_criterio", "tabela", "registro_id", "carga_id",
                                        "classe", "inter_ha", "fracao_objeto", "fracao_car", "largura_m",
                                        "data_imagem")}),
           "`detalhes_json`:", "", *_tabela(detalhes)]
    ref = registro_ref(ev["tabela"], ev["registro_id"])
    out += [f"**4. Registro de origem em `{ev['tabela']}`** ({CHAVE_REF[ev['tabela']]} = `{ev['registro_id']}`)", ""]
    out += _tabela(ref) if ref else ["Registro não encontrado no estado vigente do lago (a tabela foi recarregada ou "
                                     "o registro saiu da fonte).", ""]
    aviso = aviso_de_carga(ref, ev["carga_id"])
    if aviso:
        out += [aviso, ""]
    elif ref:
        out += ["O registro vigente é da mesma carga usada pela evidência.", ""]
    for coluna, papel in (("uuids_prodes_posterior", "que confirmou o alerta"),
                          ("uuids_prodes_anterior", "anterior ao alerta (já suprimido antes)")):
        for u in [u for u in str(detalhes.get(coluna) or "").split(";") if u]:
            prd = registro_ref("ref.desmatamento_prodes", u, res["uf"])
            out += [f"Incremento PRODES {papel} (`ref.desmatamento_prodes`, uuid = `{u}`):", ""]
            if not prd:
                out += ["Não encontrado na partição da UF no lago.", ""]
                continue
            out += _tabela(prd)
            cp = carga(prd.get("carga_id"))
            out += ["Carga do incremento em `meta.carga`:", ""]
            out += _tabela(cp) if cp else [f"Carga `{_valor(prd.get('carga_id'))}` sem linha em `meta.carga`.", ""]
    c = carga(ev["carga_id"])
    out += ["**5. Carga em `meta.carga`**", ""]
    out += _tabela(c) if c else [f"Carga `{_valor(ev['carga_id'])}` sem linha em `meta.carga`.", ""]
    out += ["**6. `diag.execucao`**", "",
            *_tabela({k: execucao[k] for k in ("execucao_id", "tipo", "iniciada_em", "comando", "versao_codigo")})]
    return out


def gerar(fichas: Path | None = None) -> str:
    execucao = ultima_demonstracao()
    out = ["# Rastreabilidade: da ficha à origem", "",
           "Gerado por `docs/evidencias/relatorio-final/04_rastreabilidade.py` a partir do lago local; não editar à "
           "mão. Colunas de documento e geometria ficam de fora da saída.", ""]
    if execucao is None:
        return "\n".join(out + ["Nenhuma execução de demonstração no lago: rode "
                                "`python -m pipeline.prediagnostico --demo` e gere de novo.", ""])
    res = lago.ler("diag.resultado_imovel")
    res = res[res["execucao_id"] == execucao["execucao_id"]].set_index("resultado_id", drop=False)
    crit = lago.ler("diag.criterio")
    crit = crit[crit["resultado_id"].isin(res.index)]
    ev = lago.ler("diag.evidencia")
    ev = ev[ev["resultado_id"].isin(res.index)].sort_values(["resultado_id", "registro_id"])
    out += [f"Última demonstração: execução `{execucao['execucao_id']}` de {_valor(execucao['iniciada_em'])}, "
            f"código `{_valor(execucao['versao_codigo'])}`, {len(res)} imóvel(is), {len(ev)} evidência(s).", ""]

    def criterio_de(e):
        return crit[(crit["resultado_id"] == e["resultado_id"]) & (crit["chave"] == e["chave_criterio"])].iloc[0]

    embargos = ev[ev["tabela"] == "ref.embargo_ibama"]
    if embargos.empty:
        out += ["## Embargo", "", "A última demonstração não tem evidência de embargo.", ""]
    else:  # de preferência um embargo que sustenta pendência (não tangente), para a cadeia mostrar uma sinalização
        sinaliza = embargos[(embargos["classe"] != "tangente")
                            & embargos.apply(lambda e: criterio_de(e)["situacao"] == "pendência", axis=1)]
        e = (sinaliza if not sinaliza.empty else embargos).iloc[0]
        out += cadeia("Embargo IBAMA", e, res.loc[e["resultado_id"]], criterio_de(e), execucao, fichas)

    alertas = ev[ev["tabela"] == "ref.alerta_deter"]
    det = alertas["detalhes_json"].map(lambda s: json.loads(s) if isinstance(s, str) else {})
    confirmados = alertas[det.map(lambda d: d.get("situacao_prodes") == "confirmado")]
    if confirmados.empty:
        out += ["## Alerta DETER confirmado pelo PRODES", "",
                "A última demonstração não tem alerta DETER confirmado pelo PRODES; nada a mostrar.", ""]
    else:
        e = confirmados.iloc[0]
        out += cadeia("Alerta DETER confirmado pelo PRODES", e, res.loc[e["resultado_id"]], criterio_de(e), execucao,
                      fichas)
        if not all(k in json.loads(e["detalhes_json"]) for k in NOVOS):
            out += ["> **Lacuna desta execução.** Ela foi gravada antes da issue #56: `detalhes_json` não traz "
                    "`fracao_prodes_posterior`, `fracao_prodes_anterior` nem `uuids_prodes_posterior`, nem "
                    "`geometria_base`. Rode `python -m pipeline.prediagnostico --demo` e gere de novo para a cadeia "
                    "chegar ao incremento PRODES.", ""]
    texto = "\n".join(out)
    assert not CPF_CNPJ.search(texto), "sequência com cara de CPF/CNPJ na saída"
    return texto


def main(saida: Path = SAIDA, fichas: Path | None = None):
    texto = gerar(fichas)
    saida.mkdir(exist_ok=True)
    (saida / "rastreabilidade.md").write_text(texto, encoding="utf-8")
    print(f"rastreabilidade gravada em {saida / 'rastreabilidade.md'} ({texto.count(chr(10))} linhas)")


if __name__ == "__main__":
    main()
