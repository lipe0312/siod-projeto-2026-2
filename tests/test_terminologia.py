"""Termos de triagem preliminar (issue #50, parecer do orientador de 30/11/2026): a ficha HTML e a tela da ficha no
console apontam indício a confirmar na fonte oficial, nunca dão veredito. Renderiza casos sintéticos (com pendência,
sem nada encontrado, inconclusivo) e procura termos proibidos no texto visível. "Sem ocorrência" e "sem pendência"
não ficam verdes. Sem rede."""

import re
from html import unescape

import pytest

from conftest import CPF_VALIDO
from pipeline import ficha_html, plano_de_acao, prediagnostico
from test_console_ficha import (DIGITOS, ficha_com_pendencia, ficha_inconclusiva, ficha_sem_pendencia, gravar,
                                tela_de)
from test_prediagnostico import DENTRO, alertas, car, diagnosticar, embargos, lista_suja, prodes

# Termos de veredito que o texto visível não pode ter (regex, sem diferenciar maiúsculas).
TERMOS_PROIBIDOS = (r"conforme", r"irregular", r"bloquead", r"\baprovad", r"\breprovad", r"\baptos?\b",
                    r"\bimpede", r"não atende", r"vedad")
# "conforme" só vale negado: "nunca é lido como “conforme”", "nunca lidos como conformes".
NEGADO = re.compile(r"\b(nunca|não)\b[^.<]{0,40}conformes?", re.IGNORECASE)


def texto_visivel(html: str) -> str:
    """Tira script, style, comentários e tags; o que sobra é o que o técnico lê."""
    html = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.DOTALL | re.IGNORECASE)
    html = re.sub(r"<!--.*?-->", " ", html, flags=re.DOTALL)
    return unescape(re.sub(r"<[^>]+>", " ", html))


def proibidos(html: str) -> list[str]:
    texto = NEGADO.sub(" ", texto_visivel(html))
    return [t for t in TERMOS_PROIBIDOS if re.search(t, texto, re.IGNORECASE)]


CONSULTA = {"gerado_em": "2026-11-23 10:00:00", "documento_informado": True,
            "prodes": {"origem": "lote", "ultimo_ano_do_imovel": 2025, "verificado_em": "2026-11-20"}}


def diagnostico(caso: str, json: bool = False) -> dict:
    """Ficha de verdade (prediagnostico.diagnosticar sobre o fixture) com plano de ação e o que falta; `json` = o
    formato que o console lê."""
    if caso == "inconclusivo":
        ficha = prediagnostico.ficha_inconclusiva("CAR não localizado")
    elif caso == "pendencia":  # CAR cancelado, embargo, desmatamento confirmado, Lista Suja: tudo junto
        ficha = diagnosticar(car("CA", "Cancelado por decisão administrativa"),
                             emb=embargos(("e1", DENTRO, None, None)), alt=alertas(("a1", DENTRO, "2025-08-28")),
                             prd=prodes(("p1", DENTRO, 2025, "2025-08-01")), ls=lista_suja(CPF_VALIDO),
                             documento=CPF_VALIDO)
    else:
        ficha = diagnosticar(car("AT", "Analisado, em conformidade com a Lei nº 12.651/2012"), documento=CPF_VALIDO)
    ficha = prediagnostico.para_json(ficha, "gado") if json else {**ficha, **plano_de_acao.montar(ficha, "gado")}
    return {"consulta": dict(CONSULTA), **ficha, "procedencia": []}


SINTETICOS = {"pendencia": ficha_com_pendencia, "sem_nada": ficha_sem_pendencia, "inconclusivo": ficha_inconclusiva}
CASOS = ("pendencia", "sem_nada", "inconclusivo")


@pytest.mark.parametrize("caso", CASOS)
def test_tela_do_console_fala_como_triagem(caso):
    for nome, ficha in ((f"term-sint-{caso}", SINTETICOS[caso]()), (f"term-real-{caso}", diagnostico(caso, json=True))):
        gravar(nome, ficha, html=None)
        status, html = tela_de(nome)
        assert status == 200
        assert proibidos(html) == [], nome
        assert CPF_VALIDO not in html and DIGITOS not in html


@pytest.mark.parametrize("caso", CASOS)
def test_ficha_html_fala_como_triagem(caso):
    html = ficha_html.renderizar(diagnostico(caso), "gado")
    assert proibidos(html) == []
    assert CPF_VALIDO not in html and DIGITOS not in html


def test_frases_novas_aparecem():
    gravar("term-pend", ficha_com_pendencia(), html=None)
    _, pend = tela_de("term-pend")
    pend = texto_visivel(pend)
    assert "Pendência que pode impedir" in pend and "(confirmar na fonte oficial)" in pend
    gravar("term-nada", ficha_sem_pendencia(), html=None)
    _, nada = tela_de("term-nada")
    assert "Nenhum indício nas fontes consultadas" in texto_visivel(nada)
    html = texto_visivel(ficha_html.renderizar(diagnostico("pendencia")))
    assert "pode impedir crédito rural ou venda sob a EUDR (confirmar na fonte oficial)" in html


def test_sem_ocorrencia_e_sem_pendencia_nao_ficam_verdes():
    assert "ok" not in {ficha_html.COR_SITUACAO["sem ocorrência"],
                        ficha_html.COR_SITUACAO["sem pendência nas fontes verificadas"]}
    html = ficha_html.renderizar(diagnostico("sem_nada"))
    assert "sem ocorrência" in html and 'class="badge ok"' not in html
    gravar("term-verde", ficha_sem_pendencia(), html=None)
    _, tela = tela_de("term-verde")
    assert "st-sem" not in tela.split('id="plano"')[0]


def test_detector_pega_termo_proibido_e_aceita_negacao():
    assert proibidos("<p>Bloqueado: 1 motivo</p>") == [r"bloquead"]
    assert proibidos("<p>O CAR está irregular e impede o crédito</p>") == [r"irregular", r"\bimpede"]
    assert proibidos("<p>Imóvel conforme</p>") == [r"conforme"]
    assert proibidos("<p>Nunca é lido como &ldquo;conforme&rdquo;. Não é atestado de conformidade.</p>") == []
    assert proibidos("<script>var x = 'conforme';</script><p>ok</p>") == []
