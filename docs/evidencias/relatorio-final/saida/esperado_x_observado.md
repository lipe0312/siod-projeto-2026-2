# Esperado × observado dos casos de triagem

Gerado por `01_esperado_x_observado.py` (offline, geometria sintética). Esperado e observado: situação do critério / resultado geral da ficha.

| # | Caso | Categoria | Critério | Esperado | Observado | Confere |
|---|---|---|---|---|---|---|
| 1 | Embargo por polígono dentro do imóvel | com indício ou pendência | `embargo` | pendência / com pendência | pendência / com pendência | sim |
| 2 | Embargo só por coordenada dentro do imóvel | com indício ou pendência | `embargo` | pendência / com pendência | pendência / com pendência | sim |
| 3 | Embargo longe do imóvel, achado pelo documento (hash) | com indício ou pendência | `embargo` | pendência / com pendência | pendência / com pendência | sim |
| 4 | Alerta DETER confirmado pelo PRODES | com indício ou pendência | `desmatamento` | pendência / com pendência | pendência / com pendência | sim |
| 5 | Alerta DETER aguardando consolidação do PRODES | com indício ou pendência | `desmatamento` | indício / com indício | indício / com indício | sim |
| 6 | Polígono PRODES 2021 (começa antes do corte) | com indício ou pendência | `desmatamento` | indício / com indício | indício / com indício | sim |
| 7 | Terra indígena regularizada sobre o imóvel | com indício ou pendência | `terra_indigena` | pendência / com pendência | pendência / com pendência | sim |
| 8 | Unidade de conservação só com ponto dentro | com indício ou pendência | `unidade_conservacao` | indício / com indício | indício / com indício | sim |
| 9 | Alerta DETER só na divisa (tangente, 10 m) | sem indício nas fontes consultadas | `desmatamento` | sem ocorrência / sem pendência nas fontes verificadas | sem ocorrência / sem pendência nas fontes verificadas | sim |
| 10 | Imóvel sem nada nas fontes | sem indício nas fontes consultadas | `embargo` | sem ocorrência / sem pendência nas fontes verificadas | sem ocorrência / sem pendência nas fontes verificadas | sim |
| 11 | Fonte de terra indígena não carregada | verificação incompleta | `terra_indigena` | inconclusivo / inconclusivo | inconclusivo / inconclusivo | sim |
| 12 | Ponto dentro de dois CARs | verificação incompleta | `car` | inconclusivo / inconclusivo | inconclusivo / inconclusivo | sim |
| 13 | PRODES indisponível com alerta dentro | verificação incompleta | `desmatamento` | inconclusivo / inconclusivo | inconclusivo / inconclusivo | sim |

**13 de 13 conferem**
