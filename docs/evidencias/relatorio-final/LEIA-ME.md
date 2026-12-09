# Relatório final: evidências de teste

Provas reprodutíveis para o relatório final, pedidas no parecer do orientador de 30/11/2026: a triagem dá a saída esperada nos três tipos de caso (com indício, sem indício nas fontes consultadas e verificação incompleta) e no caso do perímetro do CAR × talhão ([ADR 0018](../../arquitetura/adr/0018-cruzar-o-desmatamento-na-area-declarada-e-a-legalidade-no-imovel-inteiro.md)).

Os scripts rodam offline, só com geometria sintética e as fábricas de `tests/` (`test_prediagnostico.py`, `test_fontes_sobreposicao.py`, `tests/dados/area_producao/talhao.kml`), pelo mesmo caminho do pré-diagnóstico (`prediagnostico.diagnosticar`; no ponto em dois CARs, `prediagnostico.executar` com o SICAR injetado). Não leem nem gravam o lago (exceto o `04`, que só lê). Comparam **estados** (pendência, indício, sem ocorrência, inconclusivo), não frases. O documento de teste entra só como hash (HMAC com a chave de teste): nenhum CPF/CNPJ vai para a saída.

| Arquivo | O que é |
|---|---|
| `01_esperado_x_observado.py` | 13 casos: 8 com indício ou pendência (embargo por polígono, coordenada e documento; DETER confirmado pelo PRODES; DETER aguardando consolidação; PRODES 2021; TI regularizada; UC só com ponto), 2 sem indício (alerta só na divisa; imóvel sem nada) e 3 inconclusivos (fonte de TI não carregada; ponto em dois CARs; PRODES indisponível). Esperado e observado = situação do critério / resultado geral. Termina com "N de N conferem" e sai com código 1 se algum não conferir |
| `saida/esperado_x_observado.md` e `.tex` | A tabela (caso, categoria, critério, esperado, observado, confere); o `.tex` usa `booktabs` |
| `02_perimetro_x_talhao.py` | O mesmo CAR (116,9 ha) com dois alertas: A1 no imóvel e fora do talhão, A2 no talhão. Três cenários: sem área declarada (cruza o imóvel inteiro: A1 e A2), com o talhão (17,5 ha, 15,0% do CAR: o desmatamento cruza só A2; A1 vai para o resto do imóvel como risco de legalidade) e área declarada metade fora do CAR (aviso "50% da área de produção fora do imóvel do CAR") |
| `saida/perimetro_x_talhao.png`, `.tex` e `.md` | A figura (matplotlib) e a tabela com frações, alertas por polígono, situação e aviso |
| `03_matriz_cobertura.py` | matriz de cobertura AB+S (issue #52) |
| `04_rastreabilidade.py` | Cadeia de rastreabilidade (issue #56) de um embargo e de um alerta DETER confirmado pelo PRODES na **última execução de demonstração do lago**: rótulo na ficha → `diag.criterio` → `diag.evidencia` (com `detalhes_json`: frações e `uuid` do PRODES e `geometria_base`) → registro em `ref.*` (e o incremento PRODES pelo `uuid`) → carga em `meta.carga` → `diag.execucao.versao_codigo`. Com a issue #60, confere ainda o `execucao_id`/`resultado_id` que a ficha gravada mostra contra `diag.resultado_imovel`, avisa "registro recarregado: versão diferente da usada" quando o `carga_id` do registro em `ref.*` não é o da evidência, traz `largura_m` e a linha de `meta.carga` da carga de cada incremento PRODES (posterior e anterior ao alerta). Diferente dos outros, **lê o lago e o JSON das fichas** (só leitura). Sem alerta confirmado, ou com execução gravada antes da #56, diz isso na saída. Colunas de documento e geometria ficam de fora |
| `saida/rastreabilidade.md` | A cadeia, uma tabela por elo |

## Como regerar

Da raiz do repositório:

```bash
.venv/bin/python docs/evidencias/relatorio-final/01_esperado_x_observado.py   # 13 de 13 conferem
.venv/bin/python docs/evidencias/relatorio-final/02_perimetro_x_talhao.py     # 3 de 3 conferem
.venv/bin/python -m pipeline.prediagnostico --demo --sem-baixar-prodes         # se a última demonstração é anterior à #56
.venv/bin/python docs/evidencias/relatorio-final/04_rastreabilidade.py        # lê o lago
```

Cada um leva menos de 2 s. O teste `tests/test_evidencia_relatorio_final.py` roda as mesmas funções e falha se algum caso deixar de conferir (por exemplo, se uma mudança de regra do pré-diagnóstico alterar um estado).

> **Limite desta evidência.** O "esperado" foi escrito por quem escreveu as regras, sobre geometria sintética. A tabela mostra que as regras se comportam como descritas; não mede acerto sobre imóveis reais (não há gabarito externo, ADR 0012). Cada caso confere um critério e o resultado geral da ficha.
